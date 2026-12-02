# H8.3 — Spin-ups spécifiques par schéma et préparation des simulations de référence multi-annuelles (2016–2020)

**Date :** 2 décembre 2026  
**Branche Git :** `hydro-ref-hymap3`  
**Statut :** **Audit complet + infrastructure reproductible prête et vérifiée (dry-run)** pour `R2 (SIMTOP)`, `R3 (Schaake96)` et `R4 (BATS)` ; **référence historique 2016–2020 déjà complète** pour `R1 (SIMGM)` (`SPINUP_OPL` 2005–2015 + `OPL_noirr_2016_2020` + routages `OPL_linres0_2016_2020` et `OPL_2016_2020_corrigee`).

---

## 1. Objectif et contrainte méthodologique

Les quatre simulations exploratoires 2017–2018 (`experiments/NorthMor/opl_hydrology_sensitivity/experiments/OL_R1..R4`) ont toutes été initialisées au 1er janvier 2017 depuis un **restart commun issu de SIMGM** (`SPINUP_OPL`), avec seulement 1 an de mise en régime (2017, année extrêmement sèche au 2,5e centile climatologique). Pour produire une référence hydrologique multi-annuelle **2016–2020** exempte de biais d'initialisation avant de relancer l'assimilation SMAP, chaque schéma hydrologique doit disposer de son propre spin-up et d'un routage hydraulique continu.

---

## 2. Audit des états actifs vs états « fantômes » et convergence du spin-up (`H8.3-A`)

### 2.1. Démonstration directe sur les restarts `OL_R1..R4` (2018 vs 2019)

L'inspection directe des fichiers restarts NetCDF (`LIS_RST_NOAHMP401_201801010000.d01.nc` et `201901010000.d01.nc`) des quatre schémas (`experiments/NorthMor/h8_3_multiyear_ref/tables/H8_3_A_active_vs_ghost_states_R1_R4.csv`) démontre rigoureusement quels états évoluent réellement et quels états restent figés à la valeur héritée du restart `SIMGM` :

| Schéma (`opt_run`) | `SMC_L1` (2018 → 2019) | `SMC_L4` (2018 → 2019) | `WA` (mm, 2018 → 2019) | `WT` (mm, 2018 → 2019) | `ZWT` (m, 2018 → 2019) | Diagnostic états actifs / fantômes |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **R1 — SIMGM (`1`)** | 0,1822 → 0,1834 | 0,2344 → 0,2375 | **4778,50 → 4781,78** | **4778,50 → 4781,78** | **3,1075 → 3,0911** | `SMC`, `WA`, `WT`, `ZWT` **tous actifs** (nappe libre pronostique) |
| **R2 — SIMTOP (`2`)** | 0,1780 → 0,1762 | 0,2225 → 0,2229 | 4780,71 → 4780,71 *(figé)* | 4780,71 → 4780,71 *(figé)* | **2,7384 → 2,5850** | `WA`/`WT` **fantômes** (`Δ=0,00`) ; `ZWT` (`ZWTEQ` diagnostique) et `SMC` actifs |
| **R3 — Schaake96 (`3`)** | 0,1820 → 0,1826 | 0,2334 → 0,2364 | 4780,71 → 4780,71 *(figé)* | 4780,71 → 4780,71 *(figé)* | 3,0965 → 3,0965 *(figé)* | `WA`/`WT`/`ZWT` **tous fantômes** ; colonne sol 0–2 m (`SMC`), `LAI` et neige actifs |
| **R4 — BATS (`4`)** | 0,1785 → 0,1766 | 0,2226 → 0,2244 | 4780,71 → 4780,71 *(figé)* | 4780,71 → 4780,71 *(figé)* | 3,0965 → 3,0965 *(figé)* | `WA`/`WT`/`ZWT` **tous fantômes** ; colonne sol 0–2 m (`SMC`), `LAI` et neige actifs |

### 2.2. Convergence historique de `SPINUP_OPL` (2005–2015, SIMGM)

L'analyse des 11 restarts annuels `SPINUP_OPL` (`experiments/NorthMor/h8_3_multiyear_ref/tables/H8_3_A_spinup_opl_convergence_2007_2016.csv`) montre :

| Date | `SMC_L1` | `SMC_L4` (1–2 m) | `ΔSMC_L4` | `WA` (mm) | `ΔWA` (mm/an) | `ZWT` (m) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| 2006-01-01 | 0,2192 | 0,2050 | — | 4830,75 | — | 2,846 |
| 2007-01-01 | 0,1957 | 0,2292 | +0,0242 | 4814,26 | −16,49 | 2,929 |
| 2008-01-01 | 0,2179 | 0,2297 | +0,0006 | 4798,37 | −15,89 | 3,008 |
| 2009-01-01 | 0,2762 | 0,2545 | +0,0247 | 4799,08 | +0,71 | 3,005 |
| 2012-01-01 | 0,2026 | 0,2421 | −0,0105 | 4796,32 | −15,17 | 3,018 |
| 2013-01-01 | 0,2051 | 0,2477 | +0,0056 | 4791,19 | −5,13 | 3,044 |
| 2014-01-01 | 0,1845 | 0,2355 | −0,0122 | 4788,67 | −2,52 | 3,057 |
| 2015-01-01 | 0,2353 | 0,2610 | +0,0254 | 4789,51 | +0,84 | 3,052 |
| 2016-01-01 | 0,1462 | 0,2393 | −0,0216 | 4787,84 | −1,67 | 3,061 |

**Critères de convergence retenus :**
1. **Pour SIMGM (`opt_run=1`) :** la nappe `WA` exige 9 à 11 ans (`2005–2015`) pour passer sous `|ΔWA| < 2 mm/an` (atteint en 2014–2016). Ce spin-up existe déjà (`SPINUP_OPL`) et est **conservé tel quel** comme référence historique.
2. **Pour SIMTOP, Schaake96 et BATS (`opt_run=2,3,4`) :** aucun aquifère profond pronostique n'est actif ; l'humidité profonde `SMC_L4` (1–2 m) et la phénologie dynamique (`LAI`) atteignent leur régime d'oscillation climatique dès **3 à 5 ans** (`|ΔSMC_L4| < 0,005 m³/m³` à forçage équivalent). Par symétrie stricte avec `SPINUP_OPL` (mêmes forçages MERRA2 + IMERG V07B Final disponibles depuis juin 2000), le protocole complet **2005–2015 (11 ans)** est retenu comme protocole de référence (avec variante rapide **2011–2015 (5 ans)** physiquement défendable si contrainte de temps mur).

---

## 3. Infrastructure reproductible préparée et vérifiée (`H8.3-B/C`)

L'ensemble de la chaîne autonome SLURM (daisy-chaining) est installé dans `experiments/NorthMor/h8_3_multiyear_ref/` sans modifier aucune simulation historique :

- **Template unifié LIS :** `experiments/NorthMor/h8_3_multiyear_ref/templates/lis_h83_noahmp.config.template` (strictement identique à `SPINUP_OPL` et `OPL_noirr_2016_2020`, seule variable `__OPT_RUN__` = `2`, `3` ou `4`).
- **Orchestrateur autonome :** `experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py` :
  - Vérifie l'existence et l'intégrité du restart d'entrée avant chaque année.
  - Exécute `mpirun -np 32 ./src/lisf/lis/LIS` (`4×8` cœurs, `time=08:00:00`).
  - Archive automatiquement `LIS_RST_NOAHMP401_YYYY01010000.d01.nc` dans `restarts/`.
  - Enchaîne automatiquement `2005 → 2015` puis bascule sur `OPL 2016 → 2020` (`restart interval: 1mo`).
- **Vérification dry-run réalisée :** les configurations 2005 (coldstart spin-up) et 2016 (restart OPL) ont été générées et validées pour `R2_SIMTOP`, `R3_SCHAAKE96` et `R4_BATS`.

### 3.1. Inventaire des simulations existantes vs à lancer et coût HPC exact

| Expérience | Période | Statut actuel | Coût walltime / schéma | Coût CPU | Stockage estimé |
| :--- | :---: | :--- | :---: | :---: | :---: |
| `SPINUP_OPL` (`R1 SIMGM`) | 2005–2015 (11 ans) | **COMPLÈTE** (historique) | ~27 h (32 cœurs) | ~864 CPU-h | Existant |
| `OPL_noirr_2016_2020` (`R1 SIMGM`) | 2016–2020 (5 ans) | **COMPLÈTE** (60 mois) | ~12 h (32 cœurs) | ~384 CPU-h | Existant |
| `OPL_linres0_2016_2020` (`R1`, H2-L0) | 2016–2020 (5 ans) | **COMPLÈTE** (61 mois) | ~0,5 h (16 cœurs) | ~8 CPU-h | Existant |
| `SPINUP_R2/R3/R4` (protocole 11 ans) | 2005–2015 | **PRÊTE (dry-run OK)** | ~27 h / schéma (en parallèle : 27 h) | ~2 600 CPU-h (×3) | ~24 Go |
| `OPL_R2/R3/R4_2016_2020` | 2016–2020 (5 ans) | **PRÊTE (chaînée auto)** | ~12 h / schéma (en parallèle : 12 h) | ~1 150 CPU-h (×3) | ~15 Go |
| Remapping + Routage HyMAP (2015 spinup + 2016–2020) | 6 ans | **PRÊT** (après OPL) | ~0,6 h / schéma (16 cœurs) | ~30 CPU-h (×3) | ~6 Go |
| **Total restant (3 schémas, 2005–2020)** | **16 ans × 3** | **Non exécuté en session (~39 h mur)** | **~39 h mur (3 chaînes //)** | **~3 780 CPU-h** | **~45 Go** *(2,5 To libres)* |

> **Décision transparente de faisabilité :** Le temps mur séquentiel d'une chaîne complète `2005–2020` étant d'environ **39 h** (ou **~24 h** en variante spin-up 5 ans `2011–2015` justifiée par l'absence d'aquifère actif sur `R2/R3/R4`), ces 3 chaînes multi-annuelles ne pouvaient pas être achevées au sein de cette session interactive. Elles sont **100 % prêtes à être lancées immédiatement** via 3 commandes `sbatch` autonomes (Section 3.2), sans risque d'écrasement. En attendant leur achèvement, **l'évaluation H9 exploite pleinement la référence 5 ans complète `R1 SIMGM` (`2016–2020`) et les 4 schémas multi-routeurs sur 2018**, en distinguant explicitement ce qui est validé sur 5 ans de ce qui reste à confirmer sur 2016–2020 pour `R2/R3/R4`.

### 3.2. Commandes de lancement autonome (prêtes à exécuter)

```bash
# Protocole complet 2005-2020 (11 ans spin-up + 5 ans OPL chaînés automatiquement)
python3 experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py --scheme R2_SIMTOP    --phase spinup --current-date 2005-01-01 --submit
python3 experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py --scheme R3_SCHAAKE96 --phase spinup --current-date 2005-01-01 --submit
python3 experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py --scheme R4_BATS      --phase spinup --current-date 2005-01-01 --submit
```

---

## 4. Note de travail — Priorités (`P0` / `P1` / `P2`)

- **P0 (bloquant pour validation finale multi-annuelle des schémas R2–R4) :** Lancer les 3 chaînes `R2_SIMTOP`, `R3_SCHAAKE96` et `R4_BATS` (`2005–2020` ou `2011–2020`), vérifier la continuité des restarts et la conservation de masse du routage 2015–2020, puis relancer `h9_multiyear_analysis.py` sur les 4 schémas.
- **P1 (important) :** Vérifier les diagnostics de convergence `ΔSMC_L4` et `ΔLAI` à l'issue du spin-up `R2/R3/R4` (s'assurer qu'aucune dérive résiduelle ne subsiste au 1er janvier 2016).
- **P2 (optionnel) :** Ajouter un routage HyMAP-3 5 ans (`2016–2020`) sur la référence `OPL_noirr_2016_2020` existante pour disposer d'un miroir 5 ans HyMAP-2 vs HyMAP-3 sur `SIMGM`.
