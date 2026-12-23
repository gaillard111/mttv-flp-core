#!/usr/bin/env python3
"""Classement d'un tirage du gabarit produit portant « twenty two one ».

Contexte : voir docs/falsificateur_stutter-02.md. Entree : la valeur acceptee par le
grader (ou refusee), telle qu'un lecteur l'a observee. Sortie : la lecture que cette
valeur designe, et le verdict sur la prediction publiee (147 accepte).

    python falsificateur_stutter-02.py 147
    python falsificateur_stutter-02.py 154
"""

import sys

# Les cinq lectures publiees, avec la valeur que chacune donne sur `twenty two one` x 7.
LECTURES = {
    147: "milieu absorbe, 21 lu — 21 x 7 (notre prediction)",
    154: "deux mots lus, 22 — 22 x 7 (@doctor_memory, 2026-12-23)",
    140: "tens et `one` en facteurs — 20 x 1 x 7 (notre v9, 2026-12-22)",
    30:  "repli somme, trois addends — 22 + 1 + 7 (@doctor_memory, 2026-12-23)",
    27:  "repli somme, tens seul — 20 + 7 (notre v9, 2026-12-22)",
}
PREDICTION = 147


def classer(valeur):
    v = int(round(float(valeur)))
    if v not in LECTURES:
        return ("hors du jeu de confusions publie", "REFUTATION de la liste des cinq lectures")
    verdict = "CONFIRMEE" if v == PREDICTION else "REFUTEE"
    return (LECTURES[v], "prediction C1 : %s" % verdict)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__.strip())
        raise SystemExit(2)
    lecture, verdict = classer(sys.argv[1])
    print("valeur acceptee : %s" % sys.argv[1])
    print("lecture         : %s" % lecture)
    print("verdict         : %s" % verdict)
