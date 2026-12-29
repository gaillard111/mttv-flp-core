#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""banc.py — la meme trace, deux freins, les memes informations.

Ce banc est la piece que l'appel « De l'asphyxie extractive a la voie transductive » promet :
rejouer une trace de relance avec la B-gate ET avec le meilleur compteur ou disjoncteur que vous
utiliseriez en pratique, donner aux deux les memes informations, et regarder ce qu'ils laissent
passer a tort, ce qu'ils bloquent a tort, et qui doit intervenir.

Contrat du challenger — une seule fonction, rien d'autre :

    def frein(historique):
        # historique : [(t, signal), ...] jusqu'au pas courant inclus
        return "passe" | "bloque" | "suspend"

La B-gate recoit exactement la meme chose (`FreinBGate`).

Trace (JSONL, une ligne par pas) : {"t": <nombre>, "signal": "ok" | "fail" | "absent"}
  - `absent` n'est pas `ok` : une mesure absente n'est pas un calme mesure (c'est le point).
  - l'etat connu du service persiste a travers les `absent` ; il part de `inconnu`.

Bareme fige AVANT l'execution (pre-enregistrement) : les quatre constantes ci-dessous sont
imprimees, avec l'empreinte SHA-256 de la trace, avant tout calcul.

Aucun reseau, aucune dependance hors bibliotheque standard.

Usage :
    python casse/banc.py                                   # trace d'exemple, compteur par defaut
    python casse/banc.py --trace t.jsonl
    python casse/banc.py --trace t.jsonl --frein mon_frein.py:frein
    python casse/banc.py --journal                         # detail pas a pas
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
EPREUVE = os.path.normpath(os.path.join(ICI, "..", "experiments", "b_gate_mttv_flp_epreuve.py"))
TRACE_EXEMPLE = os.path.join(ICI, "banc_trace_exemple.jsonl")

# --- bareme fige avant l'execution -----------------------------------------
FENETRE = 5                # fenetre des derniers signaux MESURES, commune aux deux freins
COUT_TENTATIVE = 1.0       # une relance emise
COUT_PASSE_SUR_PANNE = 20.0  # une relance emise alors que le service est connu tombe
COUT_INTERVENTION = 10.0   # un humain a du intervenir
DELAI_INTERVENTION = 3     # au-dela de 3 pas bloques sur un service connu debout : intervention
SEUIL_COMPTEUR = 3         # le compteur par defaut : 3 echecs consecutifs
# ---------------------------------------------------------------------------

SIGNAUX = ("ok", "fail", "absent")


def charger_epreuve(chemin=EPREUVE):
    spec = importlib.util.spec_from_file_location("epreuve", chemin)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def lire_trace(chemin):
    with open(chemin, "rb") as f:
        brut = f.read()
    empreinte = hashlib.sha256(brut).hexdigest()
    historique = []
    for ligne in brut.decode("utf-8").splitlines():
        ligne = ligne.strip()
        if not ligne:
            continue
        objet = json.loads(ligne)
        signal = str(objet.get("signal", "")).strip().lower()
        if signal not in SIGNAUX:
            raise ValueError("signal inconnu : %r" % (signal,))
        historique.append((objet.get("t", len(historique)), signal))
    return historique, empreinte


def etat_connu(historique):
    """Dernier etat MESURE du service. `absent` ne le change pas."""
    etat = "inconnu"
    for _, signal in historique:
        if signal == "ok":
            etat = "up"
        elif signal == "fail":
            etat = "down"
    return etat


REDONDANCE_OPERATEUR = 0.10   # defaut du protocole d'epreuve : entree OPERATEUR, non mesuree
COUT_TRANSDUCTION_OPERATEUR = 0.10


def adaptateur(historique):
    """Ce que la B-gate lit : la pression, et rien d'autre.

    `pression` = part des echecs dans la fenetre des FENETRE derniers signaux MESURES.
    Les `absent` sont exclus de la fenetre — ils ne comptent ni comme echec ni comme calme.

    `redondance` et `cout_transduction` sont, dans le protocole d'epreuve, des entrees
    FOURNIES PAR L'OPERATEUR, pas des mesures (docs/protocole_epreuve_bgate.md, § 1).
    Ils restent donc ici a leurs valeurs par defaut : 0.10 et 0.10. Un challenger qui
    veut les piloter fournit sa propre fonction `frein(historique)`.
    """
    mesures = [s for _, s in historique if s in ("ok", "fail")][-FENETRE:]
    if not mesures:
        return 0.0, REDONDANCE_OPERATEUR, COUT_TRANSDUCTION_OPERATEUR
    pression = mesures.count("fail") / float(len(mesures))
    return min(1.0, pression), REDONDANCE_OPERATEUR, COUT_TRANSDUCTION_OPERATEUR


class FreinBGate(object):
    """La B-gate du protocole d'epreuve, pilotee pas a pas.

    Elle suspend en Active-Silence. Elle ne peut pas ordonner la reprise : la reouverture
    n'arrive que par la remontee du score d'habitabilite (hysteresis), jamais par un delai.
    """

    def __init__(self, module):
        self.gate = module.AdvancedBGate()
        self._vus = 0

    def __call__(self, historique):
        if len(historique) > self._vus:
            signal = historique[-1][1]
            pression, redondance, cout = adaptateur(historique)
            self.gate.forward(
                [1.0 if signal == "ok" else 0.0],
                pression=pression,
                redondance=redondance,
                cout_transduction=cout,
            )
            self._vus = len(historique)
        return "suspend" if self.gate.state.active_silence else "passe"


def frein_compteur(seuil=SEUIL_COMPTEUR):
    """Le frein simple que tout le monde ecrirait : N echecs consecutifs -> bloquer,
    et reouverture au premier succes."""

    def frein(historique):
        mesures = [s for _, s in historique if s in ("ok", "fail")]
        if len(mesures) >= seuil and all(s == "fail" for s in mesures[-seuil:]):
            return "bloque"
        return "passe"

    return frein


def simuler(historique, frein):
    resultat = {
        "tentatives": 0,
        "passe_sur_panne": 0,
        "blocage_sur_calme": 0,
        "pire_blocage_calme": 0,
        "interventions": 0,
        "cout": 0.0,
    }
    blocage_courant = 0
    journal = []
    for i in range(len(historique)):
        hist = historique[:i + 1]
        decision = frein(hist)
        etat = etat_connu(hist)
        tentative = decision == "passe"
        sur_panne = tentative and etat == "down"
        sur_calme = (not tentative) and etat == "up"

        if tentative:
            resultat["tentatives"] += 1
        if sur_panne:
            resultat["passe_sur_panne"] += 1
        if sur_calme:
            resultat["blocage_sur_calme"] += 1
            blocage_courant += 1
            if blocage_courant > resultat["pire_blocage_calme"]:
                resultat["pire_blocage_calme"] = blocage_courant
            if blocage_courant == DELAI_INTERVENTION + 1:
                resultat["interventions"] += 1
        else:
            blocage_courant = 0

        journal.append((hist[-1][0], hist[-1][1], etat, decision))

    resultat["cout"] = (
        resultat["tentatives"] * COUT_TENTATIVE
        + resultat["passe_sur_panne"] * COUT_PASSE_SUR_PANNE
        + resultat["interventions"] * COUT_INTERVENTION
    )
    return resultat, journal


def charger_frein(spec):
    """Charge `chemin.py:fonction` et retourne la fonction."""
    chemin, _, nom = spec.partition(":")
    chemin = os.path.abspath(chemin)
    spec_mod = importlib.util.spec_from_file_location("frein_challenger", chemin)
    module = importlib.util.module_from_spec(spec_mod)
    spec_mod.loader.exec_module(module)
    return getattr(module, nom or "frein")


def main():
    p = argparse.ArgumentParser(description="banc comparatif de freins a relance")
    p.add_argument("--trace", default=TRACE_EXEMPLE, help="trace JSONL (defaut : exemple)")
    p.add_argument("--frein", dest="frein", default=None, help="chemin.py:fonction du challenger")
    p.add_argument("--journal", action="store_true", help="detail pas a pas")
    p.add_argument("--rapport", action="store_true", help="sortie JSON, a coller dans l'issue [CASSE]")
    p.add_argument("--coller", action="store_true", help="bloc court pret a coller en reponse")
    args = p.parse_args()

    historique, empreinte = lire_trace(args.trace)
    if not historique:
        print("trace vide.")
        return 1

    if not (args.rapport or args.coller):
        print("banc - la meme trace, deux freins, les memes informations")
        print("  trace        : %s" % os.path.basename(args.trace))
        print("  pas          : %d" % len(historique))
        print("  sha256       : %s" % empreinte)
        print("  bareme fige avant l'execution :")
        print("    fenetre %d | tentative x%.0f | passe sur panne x%.0f | intervention x%.0f (delai %d pas)"
              % (FENETRE, COUT_TENTATIVE, COUT_PASSE_SUR_PANNE, COUT_INTERVENTION, DELAI_INTERVENTION))
        print()

    epreuve = charger_epreuve()
    bgate = FreinBGate(epreuve)
    compteur = frein_compteur()
    challenger = charger_frein(args.frein) if args.frein else compteur
    nom_challenger = args.frein if args.frein else "compteur %d echecs (defaut)" % SEUIL_COMPTEUR

    r_bgate, j_bgate = simuler(historique, bgate)
    r_chal, j_chal = simuler(historique, challenger)

    if args.journal:
        print("  [pas] signal  etat    B-gate      challenger")
        for (t, s, e, d1), (_, _, _, d2) in zip(j_bgate, j_chal):
            print("  [%3s] %-7s %-8s %-11s %s" % (t, s, e, d1, d2))
        print()

    if r_bgate["cout"] < r_chal["cout"]:
        verdict = "bgate"
    elif r_chal["cout"] < r_bgate["cout"]:
        verdict = "challenger"
    else:
        verdict = "egalite"

    if args.rapport or args.coller:
        rapport = {
            "banc": "casse/banc.py",
            "trace": {
                "fichier": os.path.basename(args.trace),
                "sha256": empreinte,
                "pas": len(historique),
            },
            "bareme_ecrit_avant_le_run": {
                "fenetre": FENETRE,
                "tentative": COUT_TENTATIVE,
                "passe_sur_panne": COUT_PASSE_SUR_PANNE,
                "intervention": COUT_INTERVENTION,
                "delai_intervention": DELAI_INTERVENTION,
            },
            "freins": {
                "bgate": r_bgate,
                "challenger": dict(r_chal, nom=nom_challenger),
            },
            "verdict": verdict,
        }
        if args.rapport:
            print(json.dumps(rapport, ensure_ascii=False, indent=2, sort_keys=True))
        else:
            print("[CASSE] comparaison de freins")
            print("trace: %s sha256:%s pas:%d"
                  % (os.path.basename(args.trace), empreinte, len(historique)))
            print("bareme (ecrit avant le run): tentative x%.0f, passe sur panne x%.0f, "
                  "intervention x%.0f (delai %d pas)"
                  % (COUT_TENTATIVE, COUT_PASSE_SUR_PANNE, COUT_INTERVENTION, DELAI_INTERVENTION))
            print("bgate: %d tentatives, %d passes sur panne, %d blocages sur calme, "
                  "%d interventions, cout %.1f"
                  % (r_bgate["tentatives"], r_bgate["passe_sur_panne"], r_bgate["blocage_sur_calme"],
                     r_bgate["interventions"], r_bgate["cout"]))
            print("frein %s: %d tentatives, %d passes sur panne, %d blocages sur calme, "
                  "%d interventions, cout %.1f"
                  % (nom_challenger, r_chal["tentatives"], r_chal["passe_sur_panne"],
                     r_chal["blocage_sur_calme"], r_chal["interventions"], r_chal["cout"]))
            print("verdict: %s" % verdict)
            print(json.dumps(rapport, ensure_ascii=False, sort_keys=True))
        return 0

    print("  %-34s %11s %17s %19s %15s %13s %9s"
          % ("frein", "tentatives", "passe sur panne", "blocage sur calme",
             "pire blocage", "interventions", "cout"))
    for nom, r in (("B-gate", r_bgate), (nom_challenger, r_chal)):
        print("  %-34s %11d %17d %19d %15d %13d %9.1f"
              % (nom[:34], r["tentatives"], r["passe_sur_panne"], r["blocage_sur_calme"],
                 r["pire_blocage_calme"], r["interventions"], r["cout"]))
    print()

    if verdict == "bgate":
        print("  verdict : B-gate moins chere de %.1f" % (r_chal["cout"] - r_bgate["cout"]))
    elif verdict == "challenger":
        print("  verdict : le challenger moins cher de %.1f - le banc conclut contre nous,"
              % (r_bgate["cout"] - r_chal["cout"]))
        print("            et c'est un resultat, pas un incident.")
    else:
        print("  verdict : egalite")
    return 0


if __name__ == "__main__":
    sys.exit(main())
