#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Verification arithmetique des quatre chiffres de SOPH-IA v2.0 (benchmark_T4_teaser.csv).

Ce que ce script fait : relit le CSV publie, recalcule les deux pourcentages annonces,
et derive ce que le CSV ne dit pas — le nombre de jetons implique par chaque bras.
Il signale aussi ce qui, dans les valeurs absolues, n'est pas compatible avec le materiel
annonce (Tesla T4, modele 1,5 milliard de parametres en 4 bits). Il confronte enfin le CSV
au cadre que sa propre methode nomme (138 paires), et a une mesure de reference que nous
avons faite le 2026-12-15 sur le meme GPU (mttv_bench/baselines_colab/extracted/).

Aucun reseau, aucune dependance. Usage : python verifier_chiffres.py
"""
import csv
import os

ICI = os.path.dirname(os.path.abspath(__file__))
CSV = os.path.join(ICI, "benchmark_T4_teaser.csv")

# Ordre de grandeur attendu pour la latence par jeton d'un modele de 1,5 Md en 4 bits sur T4.
# Ce n'est plus une reference declaree : la borne est encadree par une mesure a nous (section 5).
BANDE_ATTENDUE_MS = (10.0, 100.0)

# Methode publiee, section "Data" de SOPH-IA_one_pager.md.
PAIRES_PUBLIEES = 138

# Notre run de reference : Colab T4, Qwen2.5-1.5B-Instruct, fp16, batch 2, 64 lignes,
# decodage glouton, deux passes identiques, 2026-12-15.
REF_MESUREE = {
    "lignes": 64,
    "sec_pass1": 194.72,
    "sec_pass2": 94.34,
    "caracteres_reponse": 6036,
    "jetons_estimes": 1725,  # caracteres / 3.5 : estimation, pas une mesure
}


def lire():
    with open(CSV, encoding="utf-8") as f:
        lignes = [l for l in csv.reader(f) if l and l[0].strip()]
    entetes = lignes[0]
    donnees = {}
    for l in lignes[1:]:
        donnees[l[0].strip()] = dict(zip(entetes[1:], [x.strip() for x in l[1:]]))
    return entetes, donnees


def nombre(txt):
    return float(str(txt).replace("%", "").replace("+", "").replace("−", "-"))


def main():
    entetes, d = lire()
    base = nombre(d["Latency_ms_per_token"]["Baseline_5_7"])
    soph = nombre(d["Latency_ms_per_token"]["SOPH-IA_6_7"])
    t_base = nombre(d["Total_time_s"]["Baseline_5_7"])
    t_soph = nombre(d["Total_time_s"]["SOPH-IA_6_7"])

    print("colonnes du CSV : " + ", ".join(entetes))
    print("lignes          : " + ", ".join(d.keys()))
    print()

    print("--- 1. les deux pourcentages annonces, recalcules ---")
    print("  latence/jeton : %.1f -> %.1f ms  =  %+.2f %%   (annonce +11.2 %%)" % (base, soph, (soph / base - 1) * 100))
    print("  temps total   : %.1f -> %.1f s   =  %+.2f %%   (annonce -30.0 %%)" % (t_base, t_soph, (t_soph / t_base - 1) * 100))
    print()

    print("--- 2. ce que le CSV ne dit pas : le nombre de jetons implique ---")
    n_base = t_base * 1000.0 / base
    n_soph = t_soph * 1000.0 / soph
    print("  bras 5/7  : %.1f jetons  (%.1f s / %.4f s par jeton)" % (n_base, t_base, base / 1000.0))
    print("  bras 6/7  : %.1f jetons  (%+.1f %%)" % (n_soph, (n_soph / n_base - 1) * 100))
    print()
    print("  LECTURE, SOUS UNE HYPOTHESE QUI NE TIENT PAS (voir sections 3 a 5) : le bras 6/7 ecrirait")
    print("  %.0f %% de moins, et la friction serait payee par la brievete. Ce calcul suppose" % ((1 - n_soph / n_base) * 100))
    print("  que la latence par jeton et le temps total mesurent le meme objet ; rien ne le dit,")
    print("  et le carnet du run montre le contraire (voir la section 5).")
    print()

    print("--- 3. les valeurs absolues sont-elles plausibles sur le materiel annonce ? ---")
    attendu = BANDE_ATTENDUE_MS
    print("  latence par jeton annoncee : %.1f ms" % base)
    print("  bande attendue (1,5 Md, 4 bits, T4, decodage seul) : %.0f a %.0f ms" % attendu)
    ecart = base / attendu[1]
    print("  facteur                  : x%.0f" % ecart)
    if base > attendu[1]:
        print("  -> hors bande. Trois explications possibles, aucune n'est dite dans le CSV :")
        print("     (a) le chrono englobe autre chose que le decodage (prefill, chargement, 138 paires) ;")
        print("     (b) le denominateur n'est pas le nombre de jetons generes ;")
        print("     (c) le run a tourne sans cache ni batching, ce qui reste a documenter.")
    else:
        print("  -> dans la bande.")
    print()

    print("--- 4. la contradiction interne, avec la methode publiee ---")
    t_min = PAIRES_PUBLIEES * base / 1000.0
    print("  methode publiee : %d paires d'instruction" % PAIRES_PUBLIEES)
    print("  un jeton au moins par paire, a %.4f s le jeton : %.1f s" % (base / 1000.0, t_min))
    print("  or le CSV annonce un temps total de %.1f s pour ce bras" % t_base)
    if t_min > t_base:
        print("  -> %.1f s manquants : le CSV ne peut pas couvrir la methode qu'il annonce," % (t_min - t_base))
        print("     a moins que le temps total ne mesure autre chose que ce meme corpus.")
    else:
        print("  -> compatible.")
    print()

    print("--- 5. l'ancre mesuree, chez nous (2026-12-15, Colab T4) ---")
    r = REF_MESUREE
    ms_jeton = (r["sec_pass2"] * 1000.0) / r["jetons_estimes"]
    print("  %d lignes, Qwen2.5-1.5B-Instruct, fp16, batch 2, glouton, deux passes : %.2f s puis %.2f s"
          % (r["lignes"], r["sec_pass1"], r["sec_pass2"]))
    print("  reponses reelles : %d caracteres -> ~%d jetons (caracteres / 3.5 : estimation)"
          % (r["caracteres_reponse"], r["jetons_estimes"]))
    print("  soit environ %.0f ms par jeton, reponse entiere" % ms_jeton)
    print("  rapport avec le chiffre annonce : x%.0f" % (base / ms_jeton))
    print("  NB : fp16 sans quantization et batch 2 chez nous, 4 bits et batch 1 chez eux,")
    print("       ce qui ne peut que jouer contre nous, jamais pour eux.")
    print()

    print("--- 6. les nombres manquants, nommes ---")
    for i, quoi in enumerate([
        "jetons par reponse, par bras (implique ici, jamais publie)",
        "nombre de runs et dispersion (n et ecart-type absents du CSV)",
        "qui a note l'habitabilite, et a l'aveugle ou non",
        "ce que le chrono encadre exactement (naissance et fin du chronometre)",
    ], 1):
        print("  %d. %s" % (i, quoi))
    print()
    print("Aucun de ces manques ne dit que les chiffres sont faux. Ils disent qu'ils ne sont pas")
    print("verifiables en l'etat, et nomment ce qu'il faudrait publier pour qu'ils le deviennent.")


if __name__ == "__main__":
    main()
