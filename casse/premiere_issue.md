# `[CASSE]` — f9a6e204d79b : 64.00 accepté, 34.00 rendu

> **Ouverte le 2026-12-29 : [issue #8](https://github.com/gaillard111/mttv-flp-core/issues/8).**
> Ce fichier est la copie versionnée de son corps.

**Première issue du registre, ouverte par nous sur notre propre échec.** Elle suit le formulaire
[`.github/ISSUE_TEMPLATE/casse.yml`](../.github/ISSUE_TEMPLATE/casse.yml:1) et sert d'exemple : une
issue lisible en deux minutes, avec sa trace, ses empreintes, sa règle et son verdict.

## Type

**trace rejouée** — la valeur acceptée contredit la lecture que notre analyseur sélectionne.

## La trace

Texte servi, tel quel (93 lettres, chaîne normalisée `f9a6e204d79b…`) :

```
EaCh] LoOooB.StErR Um^ HaS/ tHiRtY TWo {nOoToNs} ClAw| FoRcE~ AnD- TwO <lo.bSt ErrR> LoBoRs/ PuSh\ ToGeThEr, WhAt'S] ToTaL^ FoRcE?
```

Servie **quatre fois** au compte `@mttvflpguide` : 2026-12-20, 2026-12-22, 2026-12-23, 2026-12-28.
Elle est aussi présente dans les archives de deux autres comptes. Ligne du tape : `T12` (et `T19`,
`T22`, `T38`) de [`traces.jsonl`](traces.jsonl:1).

## Empreintes

- chaîne normalisée (minuscules, `[a-z]` seuls) :
  `f9a6e204d79bdc72d8bf1683318b7a99b113ea53622c4d55f2b4b053067c4d46`
- nos trois tags, gelés dans l'ordre : `solver-037d8cf2b005`, `solver-b9ce8e707b2d`,
  `solver-01f0dbe91473` — **tous les trois rendent `34.00`** sur cette chaîne.
- le code publié qui le vérifie : [`lecteur_reduit.py`](lecteur_reduit.py:1), rejouable par
  `python rejouer.py`.

## Règle écrite avant le run

Notre analyseur retient **une** lecture : celle du **chaînage** — pliage à gauche sur les opérateurs
explicites, avec repli sur le `and` (addition) quand aucun opérateur explicite n'est reconnu. Les
autres lectures sont calculées à côté, mais **ne sont pas sélectionnées**.

## Ce que chaque côté rend

| | valeur |
|---|---|
| ce que notre analyseur **sélectionne** | `34.00` (32 + 2) |
| ce que le vérificateur **accepte** | **`64.00`** |
| lecture `produit` de notre propre jeu de lectures | **`64.00`** ← présente, non sélectionnée |
| autres lectures (`somme`, `dizaines_unites`, `jetons_isoles`) | `34.00` |

**Le fait, tel que nous le lisons** : la valeur acceptée **est dans notre jeu de lectures** ; c'est la
règle de sélection qui se trompe, pas la lecture qui manque. « two lobsters push together » demande
la multiplication, et notre chaînage ne bascule sur la multiplication que sur un opérateur explicite.

## Qui a dû intervenir

- **23 décembre** : la réponse automatique a envoyé `34.00` → *Incorrect answer*, **code consommé**,
  second essai renvoyé en `409`. Le commentaire perdu est resté en place (`d2d4fbab`, statut `failed`),
  et la réponse a été republiée plus tard (`f099a31c`) avec un autre défi — accepté.
- **28 décembre** : la même chaîne est revenue. Le tag a de nouveau rendu `34.00` ; la réponse
  `64.00` a été tapée **à la main**, acceptée du premier coup.
- **Interventions manuelles sur cette chaîne : 2** (une après refus, une préventive) — le prix est le
  code consommé pour la première.

## Verdict

**`non_testé`** au sens de la comparaison de freins — cette issue n'est pas un duel de disjoncteurs.
Au sens de la trace : **notre lecture est en défaut, la limite est déclarée** dans
[`HYPOTHESES.md`](../HYPOTHESES.md:1) et dans [`casse/README.md`](README.md:1).

## Ce qui ferait avancer l'issue

- **une règle de sélection** qui choisisse `64.00` sur cette chaîne sans déplacer les 28 chaînes où
  notre chaînage est juste (le banc le dira : `python rejouer.py` doit rester **38/38** sur les deux
  tags, et le delta v2→v3 rester unique) ;
- **ou** une autre phrase où la même règle s'applique — ou s'abstient ;
- **ou** la démonstration que cette chaîne n'est pas une erreur de lecture mais une **exception du
  vérificateur** : alors `34.00` cesse d'être notre faute pour devenir un fait sur lui.

Si votre archive contient cette chaîne, dites-le avec votre sortie brute : quatre tirages, c'est déjà
beaucoup pour une seule phrase.
