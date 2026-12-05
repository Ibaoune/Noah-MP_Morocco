# H10 — Sélection multicritère finale (2016–2020, 4 schémas × 2 routeurs harmonisés)

**Date :** 5 décembre 2026  
**Branche Git :** `hydro-ref-hymap3` *(aucune simulation nouvelle ; post-traitement des sorties H8.3)*  
**Statut :** **`TERMINÉE`** — sélection fondée exclusivement sur `2016–2020`, sans score pondéré.

Sources :
- `experiments/NorthMor/h10_multicriteria/tables/H10_final_matrix_2016_2020.csv` (Job `8479547`)
- `experiments/NorthMor/h10_multicriteria/tables/H10_final_pareto_2016_2020.csv` (Job `8479547`)
- `experiments/NorthMor/h12_final/tables/H10_pareto_robustness_full_2016_2020.csv` (32 combinaisons, post-traitement H12)
- `experiments/NorthMor/h9_multiyear/tables_4schemes_2016_2020/H9H_hydrometry_metrics_10stations.csv` (scores annuels / par station)
- Figure : **`F11_multicriteria_pareto_2016_2020`**

---

## 1. Matrice finale 2016–2020 et critères effectivement utilisés

| Routeur | Schéma | KGE Bouregreg (5 ans) | KGE humide | KGE années sèches 17/19/20 | \|PBIAS\| Bouregreg 5 ans (%) | \|PBIAS\| sec (%) | MAE JJAS (m³/s) | Récess. reproduites (%) | KGE Haut-Sebou (4 st.) | \|Biais ET\| Bouregreg (%) | r SMAP Bouregreg | Part Qsb domaine (%) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| H2-L0 | SIMGM | 0,052 | 0,014 | −0,066 | 23,6 | 36,9 | 2,369 | 53,4 | −0,270 | 18,0 | 0,855 | 61,2 |
| H2-L0 | **SIMTOP** | **0,345** | 0,355 | 0,056 | **19,2** | 51,4 | 1,800 | 68,6 | 0,095 | 17,5 | 0,856 | 66,5 |
| H2-L0 | **Schaake96** | 0,285 | 0,272 | 0,037 | 34,4 | **36,8** | **0,920** | **71,2** | −0,131 | 18,0 | 0,854 | 43,8 |
| H2-L0 | **BATS** | 0,339 | **0,362** | **0,196** | 33,5 | 47,9 | 1,600 | 63,2 | **0,291** | 17,5 | 0,857 | 36,5 |
| H3-FP1 | SIMGM | −0,180 | −0,229 | −0,308 | 23,6 | 36,7 | 2,496 | 27,6 | −0,258 | 18,0 | 0,855 | 61,2 |
| H3-FP1 | SIMTOP | 0,046 | 0,030 | −0,202 | **19,3** | 57,8 | 2,277 | 39,5 | 0,088 | 17,5 | 0,856 | 66,5 |
| H3-FP1 | Schaake96 | 0,051 | 0,022 | −0,158 | 34,0 | **38,0** | **1,028** | **47,9** | −0,100 | 18,0 | 0,854 | 43,8 |
| H3-FP1 | BATS | **0,127** | **0,144** | **−0,090** | 33,6 | 50,8 | 2,023 | 44,2 | **0,294** | 17,5 | 0,857 | 36,5 |

**Lecture des critères :**
- Les critères **ET, SMAP, part Qsb et bilan hydrique** sont **indépendants du routeur** (identiques entre H2-L0 et H3-FP1) et **peu discriminants** : |Biais ET| 17,5–18,0 %, r SMAP 0,854–0,857.
- **NA ≠ échec de reproduction** : `Rec_log10_tau_err` vaut `NA` sous H3-FP1 parce qu'aucune station n'atteint le seuil de 50 % de récessions reproduites (statut `non_reproduit` pour les 4 schémas × 2 stations). Il s'agit d'un **échec de reproduction**, non d'une métrique non applicable. À l'inverse, Pont de Mdez et Ait Khabbach en 2020 sont réellement `NA` (pas d'observation). Ces stations sont exclues des moyennes de la période concernée, et jamais comptées comme des échecs.

## 2. Front de Pareto officiel (Job `8479547`)

| Routeur | Non dominés | SIMGM dominé par | Avec récessions |
| :--- | :--- | :--- | :--- |
| H2-L0 | **SIMTOP, Schaake96, BATS** | **SIMTOP seul** | identique |
| H3-FP1 | **SIMTOP, Schaake96, BATS** | **SIMTOP seul** | identique |

Contrairement à 2018, **BATS ne domine plus SIMGM** sur 2016–2020 : son \|PBIAS\| 5 ans (33,5 %) est plus élevé que celui de SIMGM (23,6 %). Ce dernier chiffre est toutefois artificiellement bas, par compensation entre la sous-estimation de 2018 et la surestimation de 2019–2020 (voir §4).

## 3. Robustesse du classement (32 combinaisons, `H10_pareto_robustness_full_2016_2020.csv`)

Jeux de critères : `Core_Hydro_4crit` (KGE Bouregreg, |PBIAS| Bouregreg, MAE JJAS, KGE Haut-Sebou), `Core_Plus_ET_SMAP` (+ |ET|, r SMAP), `Bouregreg_Only` (3 critères Bouregreg), `With_Recessions` (+ |log10 τ|, critère incomplet sous H3-FP1).

| Période | Routeur | Core 4 crit. | + ET/SMAP | Bouregreg seul | + Récessions |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **2016–2020** | H2-L0 | SIMTOP, SCH, BATS | SIMTOP, SCH, BATS | SIMTOP, SCH, BATS | SIMTOP, SCH, BATS |
| **2016–2020** | H3-FP1 | SIMTOP, SCH, BATS | SIMTOP, SCH, BATS | SIMTOP, SCH, BATS | SIMTOP, SCH, BATS |
| **Hors 2018** | H2-L0 | **SIMGM, SCH, BATS** | 4 schémas | **SIMGM, SCH, BATS** | **SIMGM, SCH, BATS** |
| **Hors 2018** | H3-FP1 | **SIMGM, SCH, BATS** | 4 schémas | **SIMGM, SCH, BATS** | **SIMGM, SCH, BATS** |
| **Années sèches** | H2-L0 | SIMTOP, SCH, BATS | 4 schémas | **SCH, BATS** | SIMTOP, SCH, BATS |
| **Années sèches** | H3-FP1 | SIMGM, SCH, BATS | 4 schémas | SIMGM, SCH, BATS | SIMGM, SCH, BATS |
| **2018 seule** | H2-L0 | SIMTOP, SCH, BATS | SIMTOP, SCH, BATS | SIMTOP, SCH | SIMTOP, SCH, BATS |
| **2018 seule** | H3-FP1 | SIMTOP, SCH, BATS | SIMTOP, SCH, BATS | SIMTOP, SCH, BATS | SIMTOP, SCH, BATS |

**Fréquence de non-dominance sur 32 combinaisons :** **Schaake96 32/32**, **BATS 31/32**, SIMTOP 22/32, SIMGM 13/32.

**Résultat décisif — hors 2018, BATS domine SIMTOP (H2-L0, 4 critères de base) :**

| Hors 2018 (H2-L0) | KGE Bouregreg | \|PBIAS\| Bouregreg | MAE JJAS | KGE Haut-Sebou |
| :--- | :---: | :---: | :---: | :---: |
| SIMGM | −0,009 | **26,0 %** | 2,369 | −0,262 |
| SIMTOP | 0,129 | 43,7 % | 1,800 | 0,123 |
| Schaake96 | 0,049 | 38,6 % | **0,920** | −0,157 |
| **BATS** | **0,282** | 42,6 % | 1,600 | **0,147** |

Le classement favorable de SIMTOP sur 5 ans tient donc en grande partie à 2018 (KGE Lalla Chafia 0,589 en 2018). SIMGM revient sur le front hors 2018 uniquement grâce à un \|PBIAS\| plus faible, lequel résulte d'une compensation interannuelle d'erreurs ; ses KGE sont les plus faibles dans tous les cas.

**Robustesse par bassin et par année (KGE annuel journalier, H2-L0) :**

| Année | Meilleur KGE à Lalla Chafia | Meilleur KGE à Sidi Jabeur |
| :--- | :--- | :--- |
| 2016 (intermédiaire) | BATS (0,443) | BATS (0,347) |
| 2017 (sec) | SIMTOP (0,193) | BATS (0,321) |
| 2018 (humide) | SIMTOP (0,589) ≈ Schaake96 (0,574) | BATS (0,466) |
| 2019 (sec) | Schaake96 (0,317) | BATS (0,110) |
| 2020 (sec) | Schaake96 (0,403) | BATS (0,199) |

- **Sidi Jabeur : BATS 5 ans sur 5.**
- **Lalla Chafia : Schaake96 sur les années sèches 2019–2020** (PBIAS −26 % et +0,6 % ; seul schéma à KGE positif en 2020), SIMTOP en 2017–2018.
- **Haut-Sebou : BATS** (KGE 0,291 ; Azzaba 0,290, Pont de Mdez 0,448, Ain Timedrine 0,295).

**Robustesse par processus :** crues et années sèches agrégées → BATS ; étiages JJAS, récessions et stabilité volumique LC → Schaake96 ; bilan volumique 5 ans → SIMTOP ; amplitude GRACE → SIMGM (0,687), puis SIMTOP (0,670).

**Limites de ce test de robustesse :** dans la période « hors 2018 », la MAE JJAS reste calculée sur les 5 étés et les critères ET, SMAP, GRACE et récessions sont calculés sur 5 ans ; seuls KGE et PBIAS sont recalculés hors 2018. Le Haut-Sebou est évalué au pas mensuel uniquement, sur 4 stations dont une à 44 mois.

## 4. Configuration retenue (issue des données 2016–2020, sans pondération)

| Rôle | Schéma | Justification issue des données | Défaut connu |
| :--- | :--- | :--- | :--- |
| **Configuration principale** | **BATS** (`opt_run=4`) | Non dominé 31/32 ; domine SIMTOP hors 2018 ; meilleur KGE Sidi Jabeur (5/5 ans), Haut-Sebou (0,291), années sèches Bouregreg (0,196), ET GLEAM (+4,9 %) | Surestime Lalla Chafia (+66 %) ; plus faible amplitude GRACE (r 0,601, std 0,844) |
| **Configuration complémentaire** | **Schaake96** (`opt_run=3`) | Non dominé 32/32 ; meilleurs étiages JJAS (0,92 m³/s), récessions (71,2 %), Lalla Chafia sec (−17,8 %) | Sous-estime Sidi Jabeur (−53 %) et Haut-Sebou (−76 %) ; drainage bridé `SLOPE=0,10` |
| Compromis volumique (5 ans) | SIMTOP (`opt_run=2`) | Meilleur \|PBIAS\| 5 ans (19,2 %), seul à dominer SIMGM sur 2016–2020 | Avantage concentré sur 2018 ; dominé par BATS hors 2018 ; +84 % à LC en années sèches |
| Référence historique DA | SIMGM (`opt_run=1`) | Continuité avec `DA_cdf_noirr_2016_2020` | Drainage estival excessif, compensation interannuelle, artefact `float32 WA` |

**Niveau de confiance :** **moyen**. Le binôme BATS + Schaake96 est le plus robuste au sens de Pareto, mais BATS et Schaake96 encadrent les volumes de Lalla Chafia par excès et par défaut. Aucun schéma ne satisfait simultanément les volumes de Lalla Chafia, les étiages et le Haut-Sebou. La préférence provisoire antérieure pour SIMTOP n'est **pas** confirmée hors 2018.

**Routeur :** HyMAP-2 linres=0 reste la référence hydrométrique provisoire. Sous HyMAP-3 FP1, le front 2016–2020 est identique, mais toutes les récessions sont non reproduites ; HyMAP-3 FP1 reste la référence technique comparative.
