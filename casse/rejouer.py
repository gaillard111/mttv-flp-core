#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Banc de rejeu du tape : 38 tirages servis, rejoues hors ligne.

Trois controles qui DOIVENT casser si quelque chose ne tourne pas comme chez nous :

  1. les empreintes  : la chaine normalisee de chaque texte hache a la valeur publiee ;
  2. le decompte     : 38 tirages, 28 chaines distinctes, 10 doublons ;
  3. les deux tags   : le lecteur reduit en mode v2 et en mode v3 reproduit les sorties
                       publiees (38 lignes chacune), et le passage v2 -> v3 ne change
                       que DEUX valeurs, sur une seule chaine (32.00 -> 60.00).

Usage :  python rejouer.py [chemin/vers/traces.jsonl]
Sortie  : un tableau par controle + code de sortie 0 si tout tient, 1 sinon.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lecteur_reduit import lire, sha256_texte, lectures  # noqa: E402

ICI = os.path.dirname(os.path.abspath(__file__))
TAPE = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ICI, "traces.jsonl")


def charger(chemin):
    with open(chemin, encoding="utf-8") as f:
        return [json.loads(l) for l in f if l.strip()]


def main():
    recs = charger(TAPE)
    tape = [r for r in recs if r["id"].startswith("T")]
    hors = [r for r in recs if not r["id"].startswith("T")]
    echecs = []

    print("tape : %d tirages | hors tape : %d" % (len(tape), len(hors)))

    # ---- controle 1 : empreintes
    mauvais = [r["id"] for r in recs if sha256_texte(r["texte"]) != r["sha256"]]
    print("\n[1] empreintes recalculees : %d/%d conformes" % (len(recs) - len(mauvais), len(recs)))
    if mauvais:
        echecs.append("empreintes : %s" % ", ".join(mauvais))

    # ---- controle 2 : decompte
    chaines = {r["sha256"] for r in tape}
    doublons = len(tape) - len(chaines)
    ok2 = (len(tape), len(chaines), doublons) == (38, 28, 10)
    print("[2] decompte : %d tirages, %d chaines distinctes, %d doublons -> %s"
          % (len(tape), len(chaines), doublons, "conforme" if ok2 else "DIVERGENT (attendu 38/28/10)"))
    if not ok2:
        echecs.append("decompte")

    # ---- controle 3 : les deux tags, ligne a ligne
    for mode, cle in (("v2", "v2_solver_b9ce8e707b2d"), ("v3", "v3_solver_01f0dbe91473")):
        diverge = []
        for r in tape:
            attendu = r[cle]
            obtenu = lire(r["texte"], mode=mode)["valeur"]
            if (attendu or None) != (obtenu or None):
                diverge.append((r["id"], attendu, obtenu))
        print("[3] tag %s : %d/%d lignes identiques a la sortie publiee%s"
              % (mode, len(tape) - len(diverge), len(tape),
                 "" if not diverge else "  -> DIVERGENCES : %s" % diverge[:5]))
        if diverge:
            echecs.append("tag %s : %d divergence(s)" % (mode, len(diverge)))

    # ---- controle 4 : le delta v2 -> v3
    delta = []
    for r in tape:
        a, b = lire(r["texte"], mode="v2")["valeur"], lire(r["texte"], mode="v3")["valeur"]
        if a != b:
            delta.append((r["id"], r["sha256"][:12], a, b, r["acceptee"]))
    chaines_delta = {d[1] for d in delta}
    ok4 = len(delta) == 2 and len(chaines_delta) == 1
    print("[4] delta v2 -> v3 : %d valeurs changees, sur %d chaine(s) %s -> %s"
          % (len(delta), len(chaines_delta), "conforme" if ok4 else "DIVERGENT (attendu 2 valeurs, 1 chaine)",
             delta))
    if not ok4:
        echecs.append("delta v2 -> v3")

    # ---- ce que le tape dit des valeurs acceptees
    connues = [r for r in tape if r["acceptee"]]
    trouvees = [r for r in connues if lire(r["texte"], mode="v3")["valeur"] == r["acceptee"]]
    print("\nvaleurs acceptees consignees : %d/%d | retrouvees par le lecteur (v3) : %d"
          % (len(connues), len(tape), len(trouvees)))
    ratees = [r for r in connues if r not in trouvees]
    for r in ratees:
        v = lire(r["texte"], mode="v3")
        print("   MANQUEE %s %s  acceptee %s | lecteur %s (cause %s) | lectures %s"
              % (r["id"], r["sha256"][:12], r["acceptee"], v["valeur"], v["cause"],
                 {k: x for k, x in lectures(r["texte"])["lectures"].items() if x}))

    print("\n" + ("REJEU CONFORME — les quatre controles tiennent."
                 if not echecs else "REJEU NON CONFORME : " + " ; ".join(echecs)))
    return 0 if not echecs else 1


if __name__ == "__main__":
    sys.exit(main())
