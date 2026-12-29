#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lecteur reduit des devinettes anti-spam : jetons -> lectures candidates.

Ce que ce fichier est : la partie *lisible* de l'analyseur qui a servi a la serie
« second maillon » (compte @mttvflpguide). Il porte la normalisation, le lexique,
trois regles de lecture (article, adjacence, jeton non lu) et le jeu de lectures
concurrentes.

Ce qu'il n'est pas : le service qui a servi les devinettes. Il ne fait aucun appel
reseau, n'a aucune dependance (bibliotheque standard seulement), et ne demande
aucun secret.

Deux modes, parce que deux tags ont existe :
  mode="v3"  lexique avec product/products et add/adds/contribute(s)  (tag solver-01f0dbe91473)
  mode="v2"  lexique sans ces mots                                     (tag solver-b9ce8e707b2d)

Usage direct :
    python lecteur_reduit.py "EaCh] LoOooB.StErR ... "
    python lecteur_reduit.py --fichier traces.jsonl
"""
import json
import re
import sys

# ---------------------------------------------------------------- normalisation

def canon(mot):
    """Minuscules, lettres/chiffres seuls, repetitions consecutives effondrees."""
    s = re.sub(r"[^a-z0-9]", "", str(mot).lower())
    return re.sub(r"([a-z])\1+", r"\1", s)


def sha256_texte(texte):
    """Empreinte de la chaine normalisee : minuscules, lettres [a-z] seulement."""
    import hashlib
    n = re.sub(r"[^a-z]", "", str(texte).lower())
    return hashlib.sha256(n.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------- lexique

UNITES = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6,
    "seven": 7, "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12,
    "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17,
    "eighteen": 18, "nineteen": 19,
}
DIZAINES = {
    "twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60,
    "seventy": 70, "eighty": 80, "ninety": 90,
}

# mots d'operation : (mot, valeur). La cle est toujours canon(mot).
OPS = [
    ("and", "soft"), ("plus", "+"), ("add", "+"), ("added to", "+"),
    ("and gain", "+"), ("gain", "+"),
    ("adds", "+"), ("added", "+"),
    ("contribute", "+"), ("contributes", "+"), ("contributed", "+"),
    ("minus", "-"), ("less", "-"), ("subtract", "-"), ("subtracts", "-"),
    ("subtracting", "-"), ("deduct", "-"), ("take away", "-"), ("fewer", "-"),
    ("slow", "-"), ("slows", "-"), ("slowed", "-"),
    ("decreases", "-"), ("decrease", "-"), ("decreasing", "-"),
    ("reduces", "-"), ("reduce", "-"), ("drops", "-"), ("drop", "-"),
    ("falls", "-"), ("fall", "-"),
    ("times", "*"), ("multiply", "*"), ("multiplies", "*"), ("multiplying", "*"),
    ("multiplied", "*"), ("multiplied by", "*"), ("by", "*"), ("x", "*"),
    ("product", "*"), ("products", "*"),
    ("divided by", "/"),
]

# mots presents en v3 seulement (le defaut lexical du 26/12, corrige le 28/12)
V3_SEULEMENT = {"ads", "aded", "contribute", "contributes", "contributed", "product", "products"}


def construire_lexique(mode="v3"):
    lex = {}
    for mot, val in UNITES.items():
        lex[canon(mot)] = val
    for mot, val in DIZAINES.items():
        lex[canon(mot)] = val
    lex["hundred"] = 100
    lex["thousand"] = 1000
    for mot, val in OPS:
        c = canon(mot)
        if mode == "v2" and c in V3_SEULEMENT:
            continue
        lex[c] = val
    return lex


LEXIQUE = construire_lexique("v3")

# ---------------------------------------------------------------- jetons


def jetons(texte):
    """Texte brut -> jetons canoniques (le decoupage se fait sur les espaces)."""
    t = str(texte).lower()
    t = t.replace("×", " times ").replace("*", " times ").replace("÷", " divided by ")
    t = t.replace("+", " plus ").replace("−", " minus ")
    return [canon(m) for m in t.split() if canon(m)]


def _est_quantite(tok, lex):
    return tok is not None and tok in lex and isinstance(lex[tok], int)


def lire(texte, mode="v3"):
    """Retourne la lecture de l'analyseur : valeur, cause d'abstention, operandes."""
    lex = construire_lexique(mode)
    toks = jetons(texte)
    sortie, cur, en_cours, centaine, dernier_num = [], 0, False, 0, -1

    def vider():
        nonlocal cur, en_cours, centaine
        if en_cours:
            sortie.append({"type": "num", "v": cur + centaine})
            cur, centaine, en_cours = 0, 0, False

    def dernier_op():
        return sortie[-1]["v"] if sortie and sortie[-1]["type"] == "op" else None

    i = 0
    while i < len(toks):
        w = toks[i]
        v = lex.get(w)
        if v is None and re.fullmatch(r"\d+", w):
            v = int(w)
        # recollage : 'twen'+'ty' -> twenty ; 2 ou 3 jetons
        if v is None:
            for k in (3, 2):
                if i + k <= len(toks):
                    joint = "".join(toks[i:i + k])
                    if len(joint) <= 9 and joint in lex:
                        w, v = joint, lex[joint]
                        i += k - 1
                        break
        if v == 1 and w in ("one", "a", "an"):
            suivant = toks[i + 1] if i + 1 < len(toks) else None
            adjacent = dernier_num == i - 1
            if cur > 0 and adjacent:
                if w == "one" and cur % 10 == 0:
                    cur += 1
                    en_cours = True
                    dernier_num = i
                    i += 1
                    continue
                sortie.append({"type": "stutter"})
                i += 1
                continue
            if suivant is not None and not _est_quantite(suivant, lex):
                i += 1
                continue
        if v == 100:
            centaine = (cur or 1) * 100
            cur = 0
            en_cours = True
            dernier_num = i
            i += 1
            continue
        if v == 1000:
            cur = (cur + centaine or 1) * 1000
            centaine = 0
            en_cours = True
            dernier_num = i
            i += 1
            continue
        if isinstance(v, int):
            cur += v
            en_cours = True
            dernier_num = i
            i += 1
            continue
        if v == "soft":
            vider()
            sortie.append({"type": "op", "v": "soft"})
            i += 1
            continue
        if v == "*":
            if w == "by" and dernier_op() != "*":
                i += 1
                continue
            vider()
            if dernier_op() == "*":
                sortie.pop()
            sortie.append({"type": "op", "v": "*"})
            i += 1
            continue
        if v in ("+", "-", "/"):
            vider()
            sortie.append({"type": "op", "v": v})
            i += 1
            continue
        i += 1
    vider()

    nums = [s["v"] for s in sortie if s["type"] == "num"]
    explicites = [s["v"] for s in sortie if s["type"] == "op" and s["v"] != "soft"]
    ops = explicites if explicites else [("+" if s["v"] == "soft" else s["v"]) for s in sortie if s["type"] == "op"]
    stutter = any(s["type"] == "stutter" for s in sortie)

    cause = None
    if stutter:
        cause = "stutter-token"
    elif len(nums) < 2:
        cause = "too-few-operands"
    elif not [o for o in ops if o != "soft"]:
        cause = "no-operator"

    if stutter or len(nums) < 2 or (not ops and len(nums) == 2):
        return {"valeur": None, "cause": cause, "operandes": nums, "operateurs": ops}

    acc = nums[0]
    for k, op in enumerate(ops):
        if k + 1 >= len(nums):
            break
        b = nums[k + 1]
        if op == "+":
            acc += b
        elif op == "-":
            acc -= b
        elif op == "*":
            acc *= b
        elif op == "/":
            acc /= b
        else:
            return {"valeur": None, "cause": "operateur-inconnu", "operandes": nums, "operateurs": ops}
    return {"valeur": "%.2f" % acc, "cause": None, "operandes": nums, "operateurs": ops}


# ---------------------------------------------------------------- cinq lectures

def lectures(texte, mode="v3"):
    """Le jeu de lectures concurrentes d'une meme phrase.

    Ce n'est pas une vérité : c'est le jeu des lectures qu'un analyseur peut produire
    sur les memes jetons. Une valeur acceptee qui n'est dans aucune d'elles est une
    borne : elle dit que la lecture manque, pas que le verificateur a tort.
    """
    base = lire(texte, mode=mode)
    nums = base["operandes"] or []
    l = {}
    l["chaine"] = base["valeur"]
    l["somme"] = "%.2f" % sum(nums) if nums else None
    if nums:
        p = 1
        for n in nums:
            p *= n
        l["produit"] = "%.2f" % p
    else:
        l["produit"] = None
    # lecture par dizaines : 'twenty' 'two' -> 22 (dizaine + unite recolles)
    toks = jetons(texte)
    d = re.sub(r"\s+", " ", str(texte))
    d = re.sub(r"(twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety)\s+(one|two|three|four|five|six|seven|eight|nine)\b",
               lambda m: str(DIZAINES[m.group(1).lower()] + UNITES[m.group(2).lower()]), d, flags=re.I)
    l["dizaines_unites"] = lire(d, mode=mode)["valeur"]
    l["jetons_isoles"] = "%.2f" % sum(
        UNITES[c] if c in UNITES else (DIZAINES[c] if c in DIZAINES else 0) for c in toks
    ) if toks else None
    return {"lectures": l, "cause": base["cause"], "operandes": nums}


# ---------------------------------------------------------------- ligne de commande

def _resume(texte):
    r = lectures(texte)
    v = r["lectures"]
    return "v3=%s | lectures: %s" % (
        v["chaine"],
        ", ".join("%s=%s" % (k, x) for k, x in v.items() if k != "chaine"),
    )


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) >= 2 and args[0] == "--fichier":
        n = 0
        with open(args[1], encoding="utf-8") as f:
            for ligne in f:
                ligne = ligne.strip()
                if not ligne:
                    continue
                rec = json.loads(ligne)
                n += 1
                print("%s %s  %s" % (rec["id"], rec["sha256"][:12], _resume(rec["texte"])))
        print("\n%d trace(s)." % n)
    elif args:
        print(_resume(" ".join(args)))
    else:
        print(__doc__)
