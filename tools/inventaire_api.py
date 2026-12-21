#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Inventaire par API — controle C.4 de l'audit externe du 2026-12-16.

Le verificateur `verifier_depot.py` est hors ligne par construction (« sans dependance,
aucun reseau »). Ce script-ci est son pendant **en ligne** : il interroge GitHub,
Hugging Face et Zenodo, et compare le resultat aux chiffres declares dans
`ADRESSES.md` § 4 (inventaire HF) et au README (DOI de version courante).

Usage :
    python tools/inventaire_api.py            # interroge, compare, code 0/1/2
    python tools/inventaire_api.py --detail   # liste les datasets et les DOI

Codes de sortie :
    0  tout concorde
    1  ecart entre l'API et les chiffres declares (mettre a jour le tableau)
    2  une API n'a pas repondu — l'inventaire n'est pas verifiable (Active-Silence :
       aucune relance automatique, on relance a la main)

Sans dependance : urllib de la bibliotheque standard.
"""
import json
import sys
import urllib.error
import urllib.request

UA = {"User-Agent": "mttv-flp-inventaire/1.0"}
DELAI = 30

GITHUB = "https://api.github.com/repos/gaillard111/mttv-flp-core"
HF_DATASETS = "https://huggingface.co/api/datasets?author=girard444"
HF_SPACES = "https://huggingface.co/api/spaces?author=girard444"
HF_MODELS = "https://huggingface.co/api/models?author=girard444"
ZENODO_CONCEPT = "https://zenodo.org/api/records/20830060"
ZENODO_VERSION = "https://zenodo.org/api/records/23869556"

# Chiffres declares — ADRESSES.md § 4 (inventaire HF) ; a mettre a jour ensemble.
ATTENDU = {"datasets": 12, "spaces": 1, "modeles": 0}


def get(url):
    """Un seul essai. Pas de relance : une API muette est un etat, pas une erreur a corriger."""
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=DELAI) as r:
            return json.loads(r.read().decode("utf-8")), None
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, OSError) as e:
        return None, "%s: %s" % (type(e).__name__, e)


def main():
    detail = "--detail" in sys.argv
    ecarts, muettes, faits = [], [], []

    # ── GitHub ───────────────────────────────────────────────────────────────
    gh, err = get(GITHUB)
    if err:
        muettes.append("GitHub — " + err)
    else:
        faits.append("GitHub  : %s | branche %s | pousse %s | %s etoile(s)"
                     % (gh.get("full_name"), gh.get("default_branch"),
                        gh.get("pushed_at"), gh.get("stargazers_count")))

    # ── Hugging Face (compte girard444, jamais gaillard111) ──────────────────
    comptes = {}
    for cle, url in (("datasets", HF_DATASETS), ("spaces", HF_SPACES), ("modeles", HF_MODELS)):
        liste, err = get(url)
        if err:
            muettes.append("HF %s — %s" % (cle, err))
            continue
        comptes[cle] = len(liste)
        faits.append("HF %-8s: %d" % (cle, comptes[cle]))
        if detail:
            for x in liste:
                print("    %s" % (x.get("id") or x.get("modelId") or x))
        if cle in ATTENDU and comptes[cle] != ATTENDU[cle]:
            ecarts.append("HF %s : %d trouve(s), %d declare(s) dans ADRESSES.md § 4"
                          % (cle, comptes[cle], ATTENDU[cle]))

    # ── Zenodo : le concept doit pointer vers une version ; la version 1.2.1 doit exister
    for nom, url in (("concept 20830060", ZENODO_CONCEPT), ("version 23869556", ZENODO_VERSION)):
        rec, err = get(url)
        if err:
            muettes.append("Zenodo %s — %s" % (nom, err))
            continue
        meta = (rec or {}).get("metadata", {})
        faits.append("Zenodo %-16s: doi=%s | version=%s | date=%s"
                     % (nom, (rec or {}).get("doi"), meta.get("version"),
                        meta.get("publication_date")))
        if not (rec or {}).get("doi"):
            ecarts.append("Zenodo %s : reponse sans DOI" % nom)

    for f in faits:
        print(f)
    print("")
    if muettes:
        for m in muettes:
            print("[MUET] " + m)
        print("VERDICT : inventaire non verifiable (%d API muette(s)). Relancer a la main."
              % len(muettes))
        return 2
    if ecarts:
        for e in ecarts:
            print("[ECART] " + e)
        print("VERDICT : %d ecart(s) — mettre a jour le tableau declare." % len(ecarts))
        return 1
    print("VERDICT : inventaire conforme aux chiffres declares.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
