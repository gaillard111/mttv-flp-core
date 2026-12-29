#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""frein_exemple.py — le contrat du challenger, en vingt lignes.

Un frein n'est pas un programme a livrer : c'est UNE FONCTION.

    frein(historique) -> "passe" | "bloque" | "suspend"

`historique` est la liste [(t, signal), ...] jusqu'au pas courant inclus, avec
signal dans {"ok", "fail", "absent"}. C'est exactement ce que recoit la B-gate.

Usage :
    python casse/banc.py --frein casse/frein_exemple.py:frein
"""

SEUIL = 5            # celui-ci bloque apres 5 echecs consecutifs
REOUVERTURE = 2      # et ne rouvre qu'apres 2 succes consecutifs


def frein(historique):
    mesures = [s for _, s in historique if s in ("ok", "fail")]
    if len(mesures) >= SEUIL and all(s == "fail" for s in mesures[-SEUIL:]):
        return "bloque"
    if len(mesures) >= REOUVERTURE and all(s == "ok" for s in mesures[-REOUVERTURE:]):
        return "passe"
    # entre les deux : ni bloque ni certain -> suspendre est une reponse
    return "suspend"
