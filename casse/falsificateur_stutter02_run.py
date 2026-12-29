#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Premiere execution du falsificateur stutter-02, plus sa confrontation au tirage jumeau.

1. Le classifieur publie est lance sur les cinq valeurs de la liste, plus une hors liste.
2. On cherche dans le tape (traces.jsonl) une chaine qui porte l'entree `twenty two one`.
3. Sur ce tirage (famille additive), on calcule ce que donne CHACUNE des lectures publiees,
   et on regarde lesquelles survivent a la valeur acceptee.

Lecture seule. Usage : python falsificateur_stutter02_run.py
"""
import json
import os
import re
import subprocess
import sys

ICI = os.path.dirname(os.path.abspath(__file__))
TAPE = os.path.join(ICI, "traces.jsonl")
# le classifieur publie vit dans docs/ (depot) ; on essaie les deux dispositions connues
_CANDIDATS = [
    os.path.join(ICI, "..", "docs", "falsificateur_stutter-02.py"),          # depuis casse/ du depot
    os.path.join(ICI, "docs", "falsificateur_stutter-02.py"),                # depuis la racine
    os.path.join(ICI, "..", "..", "flp-french-thoughts", "mttv-flp-core-pr",
                 "docs", "falsificateur_stutter-02.py"),                     # depuis le dossier pilote
]
CLASSIFIEUR = next((p for p in _CANDIDATS if os.path.exists(p)), _CANDIDATS[0])

print("=" * 78)
print("1. LE CLASSIFIEUR PUBLIE, SUR LES CINQ VALEURS DE LA LISTE + UNE HORS LISTE")
print("=" * 78)
for v in ("147", "154", "140", "30", "27", "999"):
    out = subprocess.run([sys.executable, os.path.normpath(CLASSIFIEUR), v],
                         capture_output=True, text=True)
    lignes = [l for l in out.stdout.strip().splitlines() if l.strip()]
    print("  %-5s -> %s" % (v, " | ".join(lignes[1:])))

print()
print("=" * 78)
print("2. LE TIRAGE JUMEAU : une chaine du tape porte-t-elle `twenty two one` ?")
print("=" * 78)
sys.path.insert(0, ICI)
from lecteur_reduit import lire  # noqa: E402

recs = [json.loads(l) for l in open(TAPE, encoding="utf-8") if l.strip()]
# La signature de `twenty two one` dans NOTRE lecture : un jeton non lu (stutter), cause nommee.
trouves = [r for r in recs if lire(r["texte"], mode="v3")["cause"] == "stutter-token"]
print("  tirage(s) dont la lecture s'abstient sur un jeton non lu : %d" % len(trouves))

for r in trouves:
    print("  %s  %s  %s lettres  acceptee=%s" % (r["id"], r["sha256"][:12], r["lettres"], r["acceptee"]))
    print("     %s" % r["texte"])
    print("     v1=%s v2=%s v3=%s" % (r["v1_solver_037d8cf2b005"], r["v2_solver_b9ce8e707b2d"],
                                     r["v3_solver_01f0dbe91473"]))

if not trouves:
    print("  aucun tirage de l'archive ne porte cette entree.")
    raise SystemExit(0)

print()
print("=" * 78)
print("3. CE QUE CHAQUE LECTURE PUBLIEE DONNERAIT SUR CE TIRAGE (famille additive)")
print("=" * 78)
# Le tirage est additif : l'autre operande vaut 32 ("thirty two newtons").
# Chaque lecture publiee est transposee a la famille additive (somme au lieu de produit).
AUTRE = 32
LECTURES = [
    ("milieu absorbe, 21 lu", 21),
    ("deux mots lus, 22", 22),
    ("tens et `one` comptes tous deux (20 + 1)", 20 + 1),
    ("tens seul, 20", 20),
]
for r in trouves:
    acc = r["acceptee"]
    print("  tirage %s — valeur acceptee : %s" % (r["sha256"][:12], acc))
    for nom, v in LECTURES:
        total = AUTRE + v
        verdict = "  <-- CONCORDE" if acc and ("%.2f" % total) == acc else ""
        print("    %-38s %2d + %d = %5.2f%s" % (nom, AUTRE, v, total, verdict))
