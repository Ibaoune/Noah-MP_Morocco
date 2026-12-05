# Registre des Expériences — Projet NoahMP_Morocco

Ce document constitue le registre de référence exhaustif de toutes les simulations et expériences du projet **NoahMP_Morocco** sous NASA LIS (Land Information System) et Noah-MP 4.0.1 sur le domaine **NorthMor** (181 × 121 = 21 901 points de grille, résolution ~5 km).

---

## 1. Expériences de Production (Sanctuarisées)

| Nom de l'expérience | Type | Membres | Scaling | Irrigation | Période simulée | Statut & Sorties | Emplacement | Rôle scientifique |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **`SPINUP_OPL`** | OL (déterministe) | 1 | Aucun | Non | 2005-01-01 à 2016-01-01 | 11 ans terminés (11 tranches annuelles) | `experiments/NorthMor/SPINUP/SPINUP_OPL` | Étape 1 du spinup : équilibrage physique des stocks profonds et de la nappe. Génère le restart 20160101 pour OPL. |
| **`ENS_OPL_2015`** | Ensemble OL | 20 | Aucun | Non | 2015-01-01 à 2016-01-01 | 12 mois terminés (1 an) | `experiments/NorthMor/SPINUP/ENS_OPL_2015` | Étape 2 du spinup : propagation de la dispersion d'ensemble pour initialiser les perturbations d'assimilation. |
| **`SPINUP_DA`** | DA EnKF | 20 | Aucun | Non | 2015-04-01 à 2016-01-01 | 9 mois terminés (avr–déc 2015) | `experiments/NorthMor/SPINUP/SPINUP_DA` | Étape 3 du spinup : stabilisation du filtre EnKF avec SMAP. Génère les restarts surf + pert au 20160101 pour les runs DA 2016–2020. |
| **`OPL_noirr_2016_2020`** | OL (déterministe) | 1 | Aucun | Non | 2016-01-01 à 2021-01-01 | 60 mois terminés (100%) | `experiments/NorthMor/matrix_2016_2020/OPL_noirr_2016_2020` | Simulation de référence unperturbed (Open Loop). Sert de base au calcul de la climatologie modèle pour la CDF. |
| **`DA_nocdf_noirr_2016_2020`** | DA EnKF | 20 | Aucun (direct) | Non | 2016-01-01 à 2021-01-01 | 60 mois terminés (100%) | `experiments/NorthMor/matrix_2016_2020/DA_nocdf_noirr_2016_2020` | Assimilation SMAP brute sans correction de biais. Baseline pour quantifier l'impact de la CDF. |
| **`DA_cdf_noirr_2016_2020`** | DA EnKF | 20 | CDF matching | Non | 2016-01-01 à 2021-01-01 | 60 mois terminés (100%) | `experiments/NorthMor/matrix_2016_2020/DA_cdf_noirr_2016_2020` | Simulation DA principale de production avec CDF corrigée sur NorthMor (16 030 points terre). |
| **`CDF`** | LDT CDF matching | 1 | CDF matching | Non | 2016-01-01 à 2021-01-01 | Terminé | `experiments/NorthMor/matrix_2016_2020/CDF` | Dépendance critique : calcul des paramètres CDF modèle (`noahmp_model_cdf_NorthMor.nc`) et obs (`smap_obs_cdf_NorthMor.nc`). |
| **`_ARCHIVE_WRONG_CDF_DOMAIN`** | DA EnKF | 20 | CDF (Maroc global) | Non | 2016-01-01 à 2021-01-01 | 60 mois | `experiments/NorthMor/matrix_2016_2020/_ARCHIVE_WRONG_CDF_DOMAIN` | Archive historique : simulation initiale avec CDF calculée sur le domaine national au lieu de NorthMor. |

---

## 2. Expériences de Test et Diagnostics (`matrix_2016_2020/tests/`)

| Nom | Type | Membres | Période | Statut | Binaire LIS | Objet & Conclusion |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`DA_nocdf_TEST_nowilt`** | DA EnKF | 20 | 2018-07 à 2018-09 | 2 mois terminés | `src/lisf_nowilt/lis/LIS` | Test de l'effet du seuil de flétrissement du QC : condition `smobs - smcwlt < 0.02` désactivée dans `noahmp401_qc_soilmobs.F90`. |
| **`DA_cdf_TEST`** | DA EnKF | 20 | 2018-01 & 2018-08 | 2 mois terminés | `src/lisf/lis/LIS` | Test de validation préliminaire de la chaîne DA avec la nouvelle CDF NorthMor corrigée. |
| **`DA_cdf_TEST_1619`** | DA EnKF | 20 | 2018-01 & 2018-08 | 2 mois terminés | `src/lisf/lis/LIS` | Test de sensibilité sur la fenêtre d'échantillonnage de la CDF (calculée sur 2016–2019 au lieu de 2016–2020). |
| **`DA_repro_check_3days`** | DA EnKF | 20 | 2018-07-01 au 2018-07-04 | 3 jours terminés | `src/lisf/lis/LIS` | Test court de reproductibilité numérique du filtre EnKF sur juillet 2018. |
| **`ENS_OPL_TEST_3days`** | ENS OL | 20 | 3 jours (2018) | Terminé | `src/lisf/lis/LIS` | **NON CONCLUANT** : la dispersion des membres était héritée du restart DA initial plutôt qu'induite par les perturbations de forçage pures. |
| **`OPL_hourly_201807`** | OL (déterministe) | 1 | 2018-07 | 1 mois terminé | `src/lisf/lis/LIS` | Test diagnostique avec pas de sortie horaire pour analyser le cycle diurne en été. |

---

## 3. Expériences Prévues (`matrix_2016_2020/planned/`)

| Nom | Type | Membres | Scaling | Statut | Remarques critiques |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`DA_anomaly_noirr_2016_2020`** | DA EnKF | 20 | Anomaly (Kwon et al. 2022) | Non exécutée | Scaling par anomalies SMAP. **ATTENTION :** son template pointe actuellement vers un chemin CDF obsolète (`matrix_2016/CDF/OUTPUT_noirr/smap_cdf.nc`) et doit impérativement être mis à jour avant exécution. |
| **`ENS_OPL_2018`** | ENS OL | 20 | Aucun | Suspendue | Ensemble Open Loop 2018 (20 membres). Tâche suspendue conformément aux consignes. |

---

## 4. Module de Routage Hydraulique (`experiments/NorthMor/routing/`)

* **Simulations de référence (2016–2020)** :
  - `OPL_2016_2020_corrigee` : Routage hydrodynamique 5 ans continu Open-Loop avec paramètre `tbasflw` corrigé.
  - `DA_nocdf_2016_2020` : Routage hydrodynamique 5 ans continu SMAP DA sans CDF matching.
  - `DA_cdf_2016_2020` : Expérience prévue après validation de la CDF corrigée.
* **Prétraitements** : `ldt_hymap/` (paramètres physiographiques Augusto, `lis_input_corrigee.d01.nc`), `runoff_remap_180x120/` (remapping conservatif de $Q_s$ et $Q_{sb}$ vers la grille $180 \times 120$ à 0.05°).
* **Documentation de référence** : [`experiments/NorthMor/routing/README_HYMAP.md`](../experiments/NorthMor/routing/README_HYMAP.md) et fiches techniques d'audit associées ([`checks/`](../experiments/NorthMor/routing/checks/)).


---

## 3. Expériences de Sensibilité 2018 (`matrix_2016_2020/sensitivity_2018/`)

| Nom | Type | Membres | Période | Sorties | Binaire LIS | Objet & Hypothèse |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **`OL_ctrl_hourly_2018`** | OL (déterministe) | 1 | 2018-01-01 au 2019-01-01 | **1 heure** (inst + tavg) | `src/lisf/lis/make/LIS` (Production) | Contrôle horaire avec config production (Sakaguchi & Zeng, `OPT_RSF=1`). Sert à vérifier la reproduction exacte de OPL_noirr. |
| **`OL_rsf2_hourly_2018`** | OL (déterministe) | 1 | 2018-01-01 au 2019-01-01 | **1 heure** (inst + tavg) | `src/lisf/lis/make/LIS` (Production) | Sensibilité physique : résistance de surface alternative de Sellers 1992 (`OPT_RSF=2`, sans dépendance à SMCWLT). |
| **`DA_nocdf_nowilt_2018`** | DA EnKF | 20 | 2018-01-01 au 2019-01-01 | 1 jour (DAOBS, incréments, spread) | `src/lisf_nowilt/lis/LIS` (Patché sans filtre flétrissement) | Sensibilité DA : assimilation SMAP sans censure du point de flétrissement (`smobs - smcwlt < 0.02` désactivé). |
| **`HyMAP2_nowilt_2018`** | Routage hydrodynamique | 1 | 2018-01-01 au 2019-01-01 | 1 jour (débits stations) | `src/lisf/lis/make/LIS` (Production) | Routage HyMAP2 du ruissellement issu de DA_nocdf_nowilt_2018 après remapping 180×120. |

---

## 5. Programme Hydrologique de Référence HyMAP-3 (`H0`–`H7`, Branche `hydro-ref-hymap3`)

### 5.1 Simulations HyMAP-3 Standard (`linres=0`, `kinematic`, `floodplain=1`, 2017–2018)

Toutes les simulations utilisent le binaire `src/lisf/lis/LIS`, la grille LDT `experiments/NorthMor/routing/ldt_hymap/lis_input_corrigee.d01.nc`, 16 MPI, $\Delta t = 15\text{ mn}$, `coldstart` au `2017-01-01` (2017 mise en régime, 2018 évaluation exploratoire).

| Code H3/H4 | Schéma Noah-MP (`opt_run`) | Job SLURM | Statut & Durée | Fichiers HIST / RST | Fermeture vol. 2018 | Config & Script SLURM | Répertoire de sortie |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **`H3-R1`** *(réut. H3-STD)* | `OL_R1_SIMGM` (`1`) — identique bit à bit à `OPL_noirr_2016_2020` | `8460503` | **Terminé** (11m45s) | 730 / 25 (0 NaN) | `0,00117 %` | `routing/configs/lis_hymap3_opl_benchmark_h2_standard.config` *(contrôle : `lis_hymap3_noahmp_r1_simgm.config`)* | `experiments/NorthMor/routing/output/benchmark_h2_hymap3_standard` |
| **`H3-R2`** | `OL_R2_SIMTOP` (`2`) | `8473133` | **Terminé** (12m00s) | 730 / 25 (0 NaN) | `0,00021 %` | `routing/configs/lis_hymap3_noahmp_r2_simtop.config`<br>`routing/jobs/run_hymap3_noahmp_r2_simtop.sh` | `experiments/NorthMor/routing/output/hymap3_noahmp_r2_simtop` |
| **`H3-R3`** | `OL_R3_SCHAAKE96` (`3`) | `8473134` | **Terminé** (11m50s) | 730 / 25 (0 NaN) | `0,00187 %` | `routing/configs/lis_hymap3_noahmp_r3_schaake96.config`<br>`routing/jobs/run_hymap3_noahmp_r3_schaake96.sh` | `experiments/NorthMor/routing/output/hymap3_noahmp_r3_schaake96` |
| **`H3-R4`** | `OL_R4_BATS` (`4`) | `8473135` | **Terminé** (12m37s) | 730 / 25 (0 NaN) | `0,00117 %` | `routing/configs/lis_hymap3_noahmp_r4_bats.config`<br>`routing/jobs/run_hymap3_noahmp_r4_bats.sh` | `experiments/NorthMor/routing/output/hymap3_noahmp_r4_bats` |

### 5.2 Jobs d'Analyse HPC H4–H7 (`experiments/NorthMor/h4_h7_evaluation/`)

| Phase | Script Python | Script SLURM | Job ID (final) | Statut & Durée | Sorties principales |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **H4.2** (Forçages) | `h4_2_forcing_evaluation.py` | `run_h4_2_forcing.sh` | `8473169` | **Terminé** (32s) | 5 tables CSV (`H4_*.csv`), 5 figures PNG+PDF (`figures/H4/`) |
| **H5–H6** (Multivar. & Processus) | `h5_h6_multivariable_and_processes.py` | `run_h5_h6_multivar.sh` | `8473334` | **Terminé** (9m06s) | 8 tables CSV (`H5_*.csv`, `H6_*.csv`), 9 figures PNG+PDF (`figures/H5/`, `figures/H6/`) |
| **H4.1 & H7** (Débits, Pareto, H2/H3) | `h7_streamflow_and_multicriteria.py` | `run_h7_eval.sh` | `8473335` | **Terminé** (1m46s) | 10 tables CSV (`H4_1_*.csv`, `H7_*.csv`), 9 figures PNG+PDF (`figures/H7/`, `figures/multicriteria/`) |

### 5.3 Documentation et Archive de Référence H3–H7 (pour reprise de session)

- Protocole validé : `docs/H3_EVALUATION_PROTOCOL.md`
- Rapport scientifique complet H4–H7 : `docs/H4_H7_NOAHMP_HYDROLOGICAL_EVALUATION_2018.md`
- Synthèse exécutive H4–H7 : `docs/H4_H7_SCIENTIFIC_SYNTHESIS.md`
- Archive autonome vérifiée : `NoahMP_HyMAP3_H4_H7_Evaluation_2018.zip`
- **État pour reprise H8 :** Candidats prioritaires **`SIMTOP (R2)`** et **`BATS (R4)`** (`Schaake96` en référence étiage, `SIMGM` baseline). **Verrou P0 en entrée de H8 :** diagnostiquer l'atténuation excessive des crues et le retard de 2–11 j sous HyMAP-3 (`floodplain=1`) dans le Bouregreg par rapport à HyMAP-2 (`linres=0`), avant les spin-ups dédiés et les runs pluriannuels 2016–2020.

---

## 6. Phase H8.1 — Sensibilité HyMAP-3 `floodplain=0` vs `1` (`experiments/NorthMor/h8_1_floodplain/`)

### 6.1 Simulations HyMAP-3 `FP0` (`HYMAP3 floodplain dynamics: 0`, `linres=0`, `kinematic`, `coldstart` 2017–2018)

Toutes les simulations utilisent le même binaire `./src/lisf/lis/LIS`, le même LDT (`lis_input_corrigee.d01.nc`), les mêmes flux remappés `OL_R1..R4`, 16 MPI, $\Delta t = 15\text{ mn}$, `coldstart` au `2017-01-01` (aucun restart FP1 réutilisé), et sont comparées aux 4 runs `FP1` de la section 5.1 ainsi qu'au repère HyMAP-2 (`linres=0`, `FP1`).

| Expérience | Schéma Noah-MP | Job SLURM | Statut & Durée | Fichiers HIST / RST (NaN) | $\max|Q_{\text{fld}}|$ | Fermeture vol. 2018 | Config & Script SLURM | Répertoire de sortie |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| **`SIMGM_FP0`** | `OL_R1_SIMGM` (`1`) | `8475923` | **Terminé** (12m59s) | 730 / 25 (0) | `0,000 m³/s` | `+0,00272 %` | `routing/configs/lis_hymap3_noahmp_r1_simgm_fp0.config`<br>`routing/jobs/run_hymap3_noahmp_r1_simgm_fp0.sh` | `experiments/NorthMor/routing/output/hymap3_noahmp_r1_simgm_fp0` |
| **`SIMTOP_FP0`** | `OL_R2_SIMTOP` (`2`) | `8475924` | **Terminé** (12m30s) | 730 / 25 (0) | `0,000 m³/s` | `−0,00056 %` | `routing/configs/lis_hymap3_noahmp_r2_simtop_fp0.config`<br>`routing/jobs/run_hymap3_noahmp_r2_simtop_fp0.sh` | `experiments/NorthMor/routing/output/hymap3_noahmp_r2_simtop_fp0` |
| **`SCHAAKE96_FP0`** | `OL_R3_SCHAAKE96` (`3`) | `8475925` | **Terminé** (12m12s) | 730 / 25 (0) | `0,000 m³/s` | `+0,00497 %` | `routing/configs/lis_hymap3_noahmp_r3_schaake96_fp0.config`<br>`routing/jobs/run_hymap3_noahmp_r3_schaake96_fp0.sh` | `experiments/NorthMor/routing/output/hymap3_noahmp_r3_schaake96_fp0` |
| **`BATS_FP0`** | `OL_R4_BATS` (`4`) | `8475926` | **Terminé** (12m22s) | 730 / 25 (0) | `0,000 m³/s` | `+0,00239 %` | `routing/configs/lis_hymap3_noahmp_r4_bats_fp0.config`<br>`routing/jobs/run_hymap3_noahmp_r4_bats_fp0.sh` | `experiments/NorthMor/routing/output/hymap3_noahmp_r4_bats_fp0` |

### 6.2 Analyse et Livrables H8.1

- **Job d'analyse HPC :** `run_h8_1_analysis.sh` (`h8_1_analysis.py`), Job **`8476332`** (**Terminé**, 1m07s, `ExitCode 0:0`) → 12 tables CSV (`experiments/NorthMor/h8_1_floodplain/tables/H8_1_4A..4E_*.csv`) + 7 figures prioritaires `H8_1_F1`–`H8_1_F7` PNG 300 DPI & PDF (`experiments/NorthMor/h8_1_floodplain/figures/`).
- **Rapport complet H8.1 :** `docs/H8_1_FLOODPLAIN_SENSITIVITY.md`
- **Archive autonome vérifiée :** `NoahMP_HyMAP3_H8_1_Floodplain_Sensitivity.zip`
- **Conclusion H8.1 & état pour reprise H8.2 :** `floodplain=0` est **rejeté** (réservoir latéral stagnant : `HYMAP3_calc_fldstg_lev` reste actif tandis que `fldout=0`, ce qui multiplie `FloodStor` par 5–8× et aggrave l'écrêtage, les retards et les biais d'étiage). L'écart HyMAP-3 vs HyMAP-2 est expliqué dans le code (`fldwth=(fldare-rivare)/rivlen`, `flddph1=flddph` couplé à `rivhgt=0,50 m`, `rivman=0,1042 > fldman`). **H8.2 proposé (`local inertia` + `floodplain=2` + sensibilité contrôlée `rivman`/`rivhgt`), non encore lancé.**

---

## 7. Phases H8.2–H12 — Finalisation hydrologique Noah-MP–HyMAP (`hydro-ref-hymap3`, Décembre 2026)

### 7.1 Simulations hydrauliques H8.2-C (Vague 1 : 6 runs ; Vague 2 : 4 runs ; 16 MPI, 2017–2018)

| Expérience | Variante | Schéma | Job SLURM | Statut & Durée | `|ε_masse|` | `FloodStor` moy (Mm³) | `n_neg` | Verdict H8.2 |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `h82_kine_fp1_rivhgt_r2_simtop` | `KINE FP1 + RivHgt` | `SIMTOP` | `8476876` | **Terminé** (11m59s) | 0,010 % | 449,95 (−62 %) | 0 | **Valide (gain fort)** |
| `h82_kine_fp1_rivhgt_r4_bats` | `KINE FP1 + RivHgt` | `BATS` | `8476877` | **Terminé** (11m49s) | 0,032 % | 514,43 (−60 %) | 0 | **Valide (gain fort)** |
| `h82_iner_fp1_r2_simtop` | `Local Inertia FP1` | `SIMTOP` | `8476890` | **Terminé** (39m41s) | 0,001 % | 1775,31 (+49 %) | 1 368 | **Rejeté (`fslpmax=1e-5`)** |
| `h82_iner_fp1_r4_bats` | `Local Inertia FP1` | `BATS` | `8476891` | **Terminé** (40m41s) | 0,007 % | 2013,31 (+57 %) | 1 827 | **Rejeté (`fslpmax=1e-5`)** |
| `h82_iner_fp2_r2_simtop` | `Local Inertia FP2` | `SIMTOP` | `8476892` | **Terminé** (1h25m) | **2,619 %** | **20 795,7** | **29 408** | **Échec hydraulique (`Q=0`)** |
| `h82_iner_fp2_r4_bats` | `Local Inertia FP2` | `BATS` | `8476893` | **Terminé** (1h52m) | **6,944 %** | **25 122,0** | **23 588** | **Échec hydraulique (`Q=0`)** |
| `h82_kine_fp1_rivhgt_r1_simgm` | `KINE FP1 + RivHgt` | `SIMGM` | `8478846` | **Terminé** (12m14s) | 0,029 % | 176,48 (−73 %) | 0 | **Valide (4/4 schémas)** |
| `h82_kine_fp1_rivhgt_r3_schaake96` | `KINE FP1 + RivHgt` | `Schaake96` | `8478847` | **Terminé** (12m26s) | 0,064 % | 197,01 (−70 %) | 0 | **Valide (4/4 schémas)** |
| `h82_kine_fp1_rivman_r2_simtop` | `KINE FP1 + RivMan=0,035` | `SIMTOP` | `8478848` | **Terminé** (12m38s) | 0,004 % | 617,35 (−48 %) | 0 | **Valide (`KGE LC=+0,437`)** |
| `h82_kine_fp1_rivman_r4_bats` | `KINE FP1 + RivMan=0,035` | `BATS` | `8478849` | **Terminé** (12m38s) | 0,019 % | 688,48 (−46 %) | 0 | **Valide (`r LC=0,732`)** |

### 7.2 Jobs d'analyse H8.2–H10 et infrastructure H8.3

- **Évaluation H9 multi-annuelle 2016–2020 :** Job **`8476984`** (`h9_multiyear_analysis.py`, **Terminé**, 24m58s, `ExitCode 0:0`).
- **Évaluation finale H8.2 (17 runs 2D) + H10 Pareto (3 routeurs × 4 schémas) :** Job **`8478869`** (`h8_2_cde_evaluate.py && h10_multicriteria_pareto.py`, **Terminé**, 3m00s, `ExitCode 0:0`).
- **Infrastructure H8.3 (`2005–2020`) :** `experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py` vérifié en dry-run pour `R2_SIMTOP`, `R3_SCHAAKE96`, `R4_BATS` (non lancé en session : ~39 h mur en parallèle).
- **Archive consolidée finale vérifiée :** `NoahMP_HyMAP_H8_H12_Final_Evaluation.zip`.

---

## 8. Exécution H8.3 (2005–2020), routage harmonisé (2015–2020) et évaluation finale H9/H10 (`61 / 61 COMPLETED`, 4–5 décembre 2026)

### 8.1 Chaînes longues Noah-MP H8.3 (`afterok`, 32 MPI, `h83_job_registry.csv`)
| Chaîne | `opt_run` | Spin-up `2005–2015` | Porte spin-up | Production `2016–2020` | Statut final (`2026-12-04`) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`R2_SIMTOP`** | 2 | `8479251`–`8479261` | `8479262` (**`PASS`**) | `8479263`–`8479267` | **`17/17 COMPLETED`** (`ExitCode 0:0`, `37,4 h`, fin `13:58`) |
| **`R3_SCHAAKE96`** | 3 | `8479268`–`8479278` | `8479279` (**`PASS`**) | `8479280`–`8479284` | **`17/17 COMPLETED`** (`ExitCode 0:0`, `37,4 h`, fin `13:58`) |
| **`R4_BATS`** | 4 | `8479285`–`8479295` | `8479296` (**`PASS`**) | `8479297`–`8479301` | **`17/17 COMPLETED`** (`ExitCode 0:0`, `39,3 h`, fin `15:49`) |

*(Première tentative `8479157`/`8479174`/`8479191` échouée en 5 s sur `set -u` + `lmod`, annulée proprement et remplacée après correction `set -eo pipefail`.)*

### 8.2 Chaîne aval harmonisée (4 schémas, `coldstart 2015-01-01`, LDT original, `h83_routing_job_ids.json`)
- **Remappage 4 schémas (`2015–2020`) :** Job **`8479372`** — **`COMPLETED`** (`3m56s`, `0` flux négatif, ratio `dst/src = 1,005–1,012`).
- **4 routages `HyMAP-2 linres=0` :** Jobs **`8479373`** (`SIMGM`), **`8479374`** (`SIMTOP`), **`8479375`** (`SCHAAKE96`), **`8479376`** (`BATS`) — **`4/4 COMPLETED`** (`ExitCode 0:0`, fin `17:40`).
- **4 routages `HyMAP-3 kinematic FP1` :** Jobs **`8479377`** (`SIMGM`), **`8479378`** (`SIMTOP`), **`8479379`** (`SCHAAKE96`), **`8479380`** (`BATS`) — **`4/4 COMPLETED`** (`ExitCode 0:0`, fin `17:40`).
- **Évaluation finale H9 + H10 (4 schémas 2016–2020) :** Job **`8479547`** — **`COMPLETED`** (`1h15m36s`, `ExitCode 0:0`, fin **`2026-12-04 18:57:20`**).

### 8.3 Jobs de correction, validation et post-traitement final (zéro simulation supplémentaire)
- **H8.2 fermeture volumique exacte par restarts & classification débits inverses :** Job **`8479322`** (`h8_2_restart_balance.py`, **`COMPLETED`**, `ExitCode 0:0`) → `H8_2_D1b_restart_based_mass_balance_2018.csv`, `H8_2_D1c_negative_flow_classification_2018.csv`.
- **Smoke-tests 2018 du pipeline 4 schémas H9/H10 :** Jobs **`8479520`** (`COMPLETED`, `11m19s`) et **`8479546`** (`COMPLETED`, `53s`).
- **Post-traitement complémentaire H9–H12 (`h9_h12_final_exploitation.py`, 5 décembre 2026) :** Job **`8511396`** (a sauvegardé les 5 tables `spin-up`, `continuité`, `composantes ET`, `WaPOR v3`, `ESA CCI / ASCAT`, puis annulé à `33/45 min` sur la décompression des archives globales brutes `Copernicus LAI 300 m` `2,01 Go`/décade) + finalisation locale des 20 crues isolées (`H9H_flood_events_2016_2020_daily.csv`), robustesse Pareto 32 cas (`H10_pareto_robustness_full_2016_2020.csv`) et figures **`F01`–`F12`** / **`FS01`–`FS04`** (PNG 300 dpi + PDF).
- **Archive finale définitive vérifiée :** `NoahMP_HyMAP_Multiyear_2016_2020_Final.zip`.
