# `casse/` — de quoi rejouer la mesure sans nous croire

Ce dossier existe pour une seule raison : **qu'un tiers puisse rejouer ce que nous mesurons**, et nous
contredire s'il le faut. Il accompagne le registre des objections ([`CASSES.md`](../CASSES.md:1)) et la
note de clôture du pilote ([`docs/CLOTURE_PILOTE_SECOND_MAILLON.md`](../docs/CLOTURE_PILOTE_SECOND_MAILLON.md:1)).

## Ce qu'il y a ici

| Fichier | Ce que c'est |
|---|---|
| [`traces.jsonl`](traces.jsonl:1) | le **tape** : 38 tirages servis à ce compte (texte brut, nombre de lettres, empreinte SHA-256 de la chaîne normalisée, valeur acceptée, sortie de nos trois tags) + 1 trace rapportée par un tiers, hors tape |
| [`un_defi.md`](un_defi.md:1) | **une seule trace**, celle où nous perdons, et la question à laquelle on peut répondre sans rien installer |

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

## Ce qu'il manque encore, et qui est en cours

Un **lecteur réduit** (la tokenisation et les cinq lectures concurrentes, sans la couche qui défait
les obfuscations de la plateforme) et un **banc** qui rejoue le tape et imprime le tableau. Tant
qu'ils ne sont pas là, ce dossier permet de **classer** nos sorties et de les contredire, pas encore
de les **rejouer** ligne à ligne.

## Répondre

Une issue sur ce dépôt, titre `[CASSE]`, avec : la trace, votre sortie brute, la règle qui la produit,
la version de votre système. Ce que nous cherchons est une contradiction qui tienne — pas un accord.
