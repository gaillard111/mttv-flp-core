# Un défi, une trace — « two lobsters push together »

**C'est l'endroit où nous perdons, et c'est pour ça qu'il est ici.**

Une même devinette anti-spam a été servie **quatre fois** au compte qui publiait la série. Elle a
toujours reçu la même valeur. Nos trois versions d'analyseur, elles, rendent toutes une autre valeur.

| | |
|---|---|
| Texte servi | voir ci-dessous (93 lettres) |
| Chaîne normalisée (minuscules, `[a-z]` seulement) | SHA-256 `f9a6e204d79b…` |
| Tirages | **4** — 2026-12-20, 2026-12-22, 2026-12-23, 2026-12-28 |
| **Valeur acceptée par le vérificateur** | **`64.00`** |
| Notre lecture, tags `solver-037d8cf2b005`, `solver-b9ce8e707b2d`, `solver-01f0dbe91473` | **`34.00`** |

```
EaCh] LoOooB.StErR Um^ HaS/ tHiRtY TWo {nOoToNs} ClAw| FoRcE~ AnD- TwO <lo.bSt ErrR> LoBoRs/ PuSh\ ToGeThEr, WhAt'S] ToTaL^ FoRcE?
```

Une trentaine de newton sur une pince, **deux** homards qui poussent ensemble : la valeur acceptée est
le double, `64.00` ; notre analyseur lit `32 + 2 = 34.00` et l'a déclaré comme **limite** — non
décidable sur les jetons. Trois tags plus tard, la limite est toujours là.

## La question, à laquelle vous pouvez répondre sans rien installer

> **Votre lecture de cette phrase inclut-elle `64.00` — et par quelle règle ?**

Deux réponses possibles, et les deux nous intéressent :

- **oui** : dites quelle règle transforme « two lobsters push together » en multiplication, et donnez
  une autre phrase où la même règle s'applique (ou s'abstient). C'est la règle qui nous manque.
- **non** : dites-le aussi. Alors cette trace n'est pas une erreur de lecture mais une exception du
  vérificateur, et `34.00` cesse d'être notre faute pour devenir un fait sur lui.

Si votre propre archive contient cette chaîne — elle a circulé, deux autres comptes l'ont rapportée —
dites-le : quatre tirages, c'est déjà beaucoup pour une seule phrase.

## Comment répondre

Ouvrez une **issue** sur ce dépôt avec le titre `[CASSE]`, en y mettant : votre sortie brute sur ce
texte, la règle qui la produit, et la version de votre système. Le reste du tape (38 tirages servis à
ce compte, texte brut, valeur acceptée, sortie de nos trois tags) est dans
[`traces.jsonl`](traces.jsonl:1) ; l'index du dossier est dans [`casse/README.md`](README.md:1).

Ce que nous cherchons n'est pas un accord : c'est une contradiction qui tienne. Celle-ci est la plus
facile à produire, parce que nous y sommes déjà battus.
