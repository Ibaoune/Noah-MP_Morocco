# H8–H12 — Document de reprise et de continuité (`HANDOFF`)

**Date :** 2 décembre 2026  
**Répertoire racine :** `/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco`  
**Branche Git :** `hydro-ref-hymap3` *(aucune opération d'écriture Git effectuée durant cette mission)*

---

## 1. État exact des livrables terminés

| Phase | Statut | Artefacts principaux produits |
| :--- | :--- | :--- |
| **H8.1** | **TERMINÉE** | `docs/H8_1_FLOODPLAIN_SENSITIVITY.md`, `NoahMP_HyMAP3_H8_1_Floodplain_Sensitivity.zip` |
| **H8.2** | **TERMINÉE** | `docs/H8_2_HYDRAULIC_CONFIGURATION.md`, `docs/AUGUSTO_HYMAP_TECHNICAL_NOTE.md`, 10 runs HyMAP-3 (`8476876`–`8476877`, `8476890`–`8476893`, `8478846`–`8478849`), éval `8478869`, 9 tables CSV, 6 figures (`H8_2_fig1`–`fig6`) |
| **H8.3** | **PRÉPARÉE & VÉRIFIÉE (dry-run OK)** | `docs/H8_3_SPINUP_AND_REFERENCE_RUNS.md`, audit états actifs/fantômes & convergence `SPINUP_OPL` (2 tables CSV), orchestrateur autonome `chain_h83_scheme.py` + configs générées pour `R2`, `R3`, `R4` *(exécution ~39 h mur non lancée en session)* |
| **H9** | **TERMINÉE (5 ans SIMGM + forcings complets ; R2–R4 2016–2020 en attente H8.3)** | `docs/H9_MULTIYEAR_EVALUATION_2016_2020.md`, job `8476984`, 8 tables CSV, 4 figures (`H9_fig1`–`fig4`) |
| **H10** | **TERMINÉE (multi-routeurs 2018)** | `docs/H10_MULTICRITERIA_SELECTION.md`, job `8478869`, 2 tables Pareto, `H10_fig1` |
| **H11** | **TERMINÉE (diagnostics & protocoles)** | `docs/H11_TARGETED_SENSITIVITY.md` (H11.1–H11.4, zéro modification code compilé) |
| **H12** | **TERMINÉE** | `docs/H12_FINAL_HYDROLOGICAL_SYNTHESIS.md`, `docs/NOAHMP_HYMAP_REFERENCE_CONFIGURATION.md`, `docs/PAPER_HYDROLOGY_OUTLINE.md`, `NoahMP_HyMAP_H8_H12_Final_Evaluation.zip` |

---

## 2. Actions prioritaires pour la prochaine session

### P0 — Immédiatement exécutable
1. **Lancer les chaînes multi-annuelles H8.3 (`2005–2020`)** pour `R2_SIMTOP`, `R3_SCHAAKE96` (et `R4_BATS`) :
   ```bash
   python3 experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py --scheme R2_SIMTOP    --phase spinup --current-date 2005-01-01 --submit
   python3 experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py --scheme R3_SCHAAKE96 --phase spinup --current-date 2005-01-01 --submit
   python3 experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py --scheme R4_BATS      --phase spinup --current-date 2005-01-01 --submit
   ```
   *(Durée estimée : ~39 h mur en parallèle sur 3×32 cœurs ; espace requis : ~45 Go sur 2,5 To disponibles.)*
2. **Relire et décider de l'envoi de `docs/AUGUSTO_HYMAP_TECHNICAL_NOTE.md`** à Augusto Getirana (note volontairement non envoyée).

### P1 — Après achèvement de H8.3
3. Remapper et router `OPL_R2/R3/R4_2016_2020` (avec 2015 comme année de spin-up hydraulique) sous `HyMAP-2 linres=0` et `HyMAP-3` (paramètres révisés dès retour d'Augusto).
4. Étendre `experiments/NorthMor/h9_multiyear/scripts/h9_multiyear_analysis.py` et `h10_multicriteria_pareto.py` aux 4 schémas sur 2016–2020 pour faire passer `NOAHMP_HYMAP_REFERENCE_CONFIGURATION.md` du statut **`PROVISOIRE`** au statut **`VALIDÉE`**.
5. Recalculer les **CDF SMAP 2016–2020 propres au schéma retenu** avant toute nouvelle expérience EnKF SMAP.

### P2 — Compléments scientifiques ciblés
6. Expérience isolée `GENPARM_slope035.TBL` sur `Schaake96` (sans recompilation, H11.2).
7. Sensibilité précipitations désagrégées ERA5/MSWEP sur le Haut-Sebou (H11.1) et validation `FloodedFrac` Gharb via JRC GSW / Sentinel-1.
