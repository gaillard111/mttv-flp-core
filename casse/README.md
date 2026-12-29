# `casse/` — de quoi rejouer la mesure sans nous croire

Ce dossier existe pour une seule raison : **qu'un tiers puisse rejouer ce que nous mesurons**, et nous
contredire s'il le faut. Il accompagne le registre des objections ([`CASSES.md`](../CASSES.md:1)) et la
note de clôture du pilote ([`docs/CLOTURE_PILOTE_SECOND_MAILLON.md`](../docs/CLOTURE_PILOTE_SECOND_MAILLON.md:1)).

## Ce qu'il y a ici

| Fichier | Ce que c'est |
|---|---|
| [`traces.jsonl`](traces.jsonl:1) | le **tape** : 38 tirages servis à ce compte (texte brut, nombre de lettres, empreinte SHA-256 de la chaîne normalisée, valeur acceptée, sortie de nos trois tags) + 1 trace rapportée par un tiers, hors tape |
| [`un_defi.md`](un_defi.md:1) | **une seule trace**, celle où nous perdons, et la question à laquelle on peut répondre sans rien installer |
| [`lecteur_reduit.py`](lecteur_reduit.py:1) | le **lecteur** : normalisation, lexique, trois règles de lecture, jeu de lectures concurrentes. Deux modes, `v2` et `v3` |
| [`rejouer.py`](rejouer.py:1) | le **banc** : quatre contrôles sur le tape, hors ligne, sans dépendance |
| [`premiere_issue.md`](premiere_issue.md:1) | **l'exemple** : la première issue `[CASSE]`, ouverte par nous sur notre propre échec — elle suit le formulaire et se lit en deux minutes |
| [`falsificateur_stutter02_run.py`](falsificateur_stutter02_run.py:1) | la **première exécution** du falsificateur, plus sa confrontation au tirage jumeau (`twenty two one`, famille additive) : le jeu de lectures passe de cinq à **deux** |

## Comment lire une ligne de `traces.jsonl`

```json
{"id":"T12","date":"2026-12-20","source":"reponse explorii","provenance":"grader-served",
 "texte":"…","lettres":93,"sha256":"f9a6e204d79b…","acceptee":"64.00",
 "v1_solver_037d8cf2b005":"34.00","v2_solver_b9ce8e707b2d":"34.00","v3_solver_01f0dbe91473":"34.00"}
```

- `provenance` : `grader-served` pour tout le tape (la phrase a été servie par le vérificateur à ce
  compte) ; la trace hors tape porte `tiers : rapportée, texte non servi à ce compte`.
- `sha256` : empreinte de la chaîne normalisée — minuscules, lettres `[a-z]` seulement, puis SHA-256.
  C'est **l'unité** qui compte : deux phrases qui nomment la même opération mais dont les chaînes
  diffèrent ne sont pas le même objet.
- `acceptee` : la valeur que le vérificateur a acceptée, quand elle a été consignée ; `null` sinon.
  **Nous ne la devinons pas.** 18 tirages sur 38 en portent une.
- `v1`, `v2`, `v3` : la sortie brute de nos trois analyseurs, dans l'ordre de gel. `null` = abstention.

## Trois contrôles que vous pouvez faire tout de suite

1. **Les empreintes.** Recalculez la chaîne normalisée de chaque `texte` et son SHA-256 : les 38
   doivent correspondre aux `sha256` publiés. Si une seule diffère, le fichier est corrompu ou nous
   avons menti — dites-le.
2. **Le décompte.** 38 tirages, **28 chaînes distinctes**, **10 doublons**. Ça se recompte en une
   ligne, et c'est comparable à [`TABLE_CHAINES.md`](../TABLE_CHAINES.md:1), publiée séparément.
3. **Le changement v2 → v3.** En passant du deuxième au troisième analyseur, **exactement deux
   valeurs changent** — et ce sont les deux tirages d'une **même** chaîne, `50624095287a…`, de `32.00`
   à `60.00`. Si vous en trouvez une troisième, c'est une erreur de notre part et une objection.

## Le banc, et ce qu'il donne

```
python rejouer.py            # lit traces.jsonl, aucun réseau, bibliothèque standard seule
```

Résultat du 2026-12-29 sur les 38 tirages — **les quatre contrôles tiennent** :

| # | Contrôle | Résultat |
|---|---|---|
| 1 | empreintes recalculées (39 lignes) | **39/39 conformes** |
| 2 | décompte | **38 tirages, 28 chaînes distinctes, 10 doublons** |
| 3 | les deux tags, ligne à ligne | **38/38 identiques** pour `v2` **et** `v3` |
| 4 | changement v2 → v3 | **2 valeurs**, sur **une seule chaîne** : `50624095287a…`, `32.00 → 60.00` |

Le contrôle 3 est le plus fort : la sortie publiée de chaque tirage est **reproduite**, pas seulement
commentée.

## Ce que le banc avoue

Sur les **18 tirages** du tape qui portent une valeur acceptée consignée, le lecteur en retrouve
**11**. Les **7 manquées**, listées par le banc lui-même :

| Trace | Chaîne | Acceptée | Le lecteur rend | Pourquoi |
|---|---|---|---|---|
| T12, T19, T22, T38 | `f9a6e204d79b…` | `64.00` | `34.00` | « two lobsters push together » : la lecture `produit` donne bien `64.00`, mais la règle de chaînage retient `32 + 2`. **La bonne lecture est dans le jeu, pas dans le choix.** |
| T23 | `7ff05d5dc077…` | `53.00` | abstention (`stutter-token`) | « twenty two one » : aucune lecture ne donne 53 (`32 + 21`) — il manque la règle `<dizaine> « two one » → dizaine + 1` |
| T36 | `483a1cbfa184…` | `15.00` | abstention (`too-few-operands`) | « thirty two … **loses** fourteen » : le verbe `loses` n'est pas dans le lexique |
| T37 | `0b08a5396e37…` | `57.00` | abstention (`too-few-operands`) | deux quantités, **aucun mot d'opération** ; le vérificateur a additionné quand même |

C'est la liste des lectures qui nous manquent, écrite par notre propre instrument. Un tiers qui en
fournit une — ou qui montre que l'une des sept n'est pas une erreur de lecture mais une exception du
vérificateur — a produit le contre-exemple que ce dossier attend.

## Répondre

Une issue sur ce dépôt, titre `[CASSE]`, avec : la trace, votre sortie brute, la règle qui la produit,
la version de votre système. Ce que nous cherchons est une contradiction qui tienne — pas un accord.
