# Journal de Progression Persistant — Mission H8.2–H12 (`NoahMP_Morocco`)

**Branche Git :** `hydro-ref-hymap3`  
**Début de mission :** 2026-12-02 15:10 (+01) | **Clôture :** 2026-12-02 22:40 (+01)  
**Objectif :** Construire, évaluer et documenter une configuration Open-Loop de référence Noah-MP–HyMAP sur le domaine NorthMor avant toute reprise de l'assimilation SMAP.

## Tableau de suivi des phases

| Phase | Statut | Début | Fin | Notes / Jobs SLURM |
| :--- | :---: | :---: | :---: | :--- |
| **H8.2-A** Provenance paramètres LDT & Augusto | `DONE` | 15:10 | 15:28 | Audit 24 binaires `lis_param/` vs `lis_input_corrigee.d01.nc` (`max|diff|=0`), `H8_2_A_parameter_provenance_table.csv`, `H8_2_fig1`, `H8_2_fig2` |
| **H8.2-B** Diagnostic ciblé chenal–plaine (5 zones) | `DONE` | 15:20 | 15:28 | 5 mailles (`Lalla Chafia`, `Sidi Jabeur`, `Azzaba`, `Gharb`, `Dar El Hamra`), `H8_2_B_five_cells_diagnostic_2018.csv`, `H8_2_fig3` |
| **H8.2-C/D/E** Sensibilités hydrauliques & décision routeur | `DONE` | 15:23 | 22:36 | Vague 1 (6 runs : `8476876`–`8476877`, `8476890`–`8476893`) + Vague 2 (4 runs : `8478846`–`8478849`) + éval `8478869` ; `docs/H8_2_HYDRAULIC_CONFIGURATION.md` + `docs/AUGUSTO_HYMAP_TECHNICAL_NOTE.md` |
| **H8.3** Initialisations propres & runs pluriannuels 2016–2020 | `READY` | 15:52 | 22:19 | Audit états actifs/fantômes (`R1–R4`) & convergence `SPINUP_OPL` ; orchestrateur `chain_h83_scheme.py` dry-run OK (`R2`, `R3`, `R4`) ; ~39 h mur non exécutées en session ; `docs/H8_3_SPINUP_AND_REFERENCE_RUNS.md` |
| **H9** Évaluation pluriannuelle 2016–2020 | `DONE` | 15:47 | 22:19 | Job `8476984` (24m58s) : H9.1 complet 2016–2020 (IMERG/MSWEP/ERA5 + clim 81–20), H9.2–H9.4 complets 2016–2020 sur `R1 SIMGM` (GLEAM/WaPOR/SMAP D8/GRACE + 10 stations ABH) ; `docs/H9_MULTIYEAR_EVALUATION_2016_2020.md` |
| **H10** Sélection multicritère & Pareto | `DONE` | 22:20 | 22:37 | Job `8478869` : matrice 8 dimensions × 3 routeurs (`H2_L0`, `H3_KINE_FP1`, `H3_KINE_HGT`), front de Pareto invariant (`{SIMTOP, Schaake96, BATS}`, `SIMGM` dominé mais conservé réf. DA) ; `docs/H10_MULTICRITERIA_SELECTION.md` |
| **H11** Sensibilités ciblées & qualification Faster | `DONE` | 15:52 | 22:20 | Attribution précipitations Sebou, mécanisme `SLOPE=0,10` (`GENPARM.TBL:L4`), processus non représentés, protocole Faster ; `docs/H11_TARGETED_SENSITIVITY.md` |
| **H12** Récit final, figures, article, transition DA & ZIP | `DONE` | 22:21 | 22:42 | `H12_FINAL_HYDROLOGICAL_SYNTHESIS.md`, `NOAHMP_HYMAP_REFERENCE_CONFIGURATION.md`, `PAPER_HYDROLOGY_OUTLINE.md`, `H8_H12_HANDOFF.md`, `NoahMP_HyMAP_H8_H12_Final_Evaluation.zip` |

## Journal chronologique résumé

- **15:10–15:28** : Audit complet LDT vs binaires Augusto (`H8.2-A`) et diagnostic 5 mailles (`H8.2-B`). Preuve exacte : `rivhgt=0,50 m` et `rivman=0,10416` sur 99,94 % des mailles ; `Dar El Hamra` 100 % identique entre H2 et H3 faute de débordement.
- **15:23–22:11** : Exécution H8.2-C Vague 1 (6 runs : `KINE_HGT` ~11,7 min, `INER_FP1` ~40 min, `INER_FP2` ~85–112 min) et analyse multi-annuelle H9 (`8476984`, 24m58s). Découvertes majeures : `INER_FP2` échoue hydrauliquement (`Q=0`, 2,6–6,9 % erreur masse), `INER_FP1` aggrave le stockage (`fslpmax=1e-5`), `KINE_HGT` coupe `FloodStor` de −62 % ; en H9, 2018 est au 92,5e centile et `SIMGM` explose à `+130 %` en 2019–2020.
- **22:17–22:34** : Exécution H8.2-C Vague 2 (4 runs : `KINE_HGT` sur `SIMGM`/`Schaake96` + `KINE_MAN` isolé `rivman=0,035` sur `SIMTOP`/`BATS`, jobs `8478846`–`8478849`, ~12 min) + évaluation finale chaînée H8.2 + H10 (`8478869`, 3 min).
- **22:18–22:42** : Rédaction de tous les rapports finaux (H8.2, Note Augusto, H8.3, H9, H10, H11, H12, Référence, Plan article, Handoff), mise à jour `RUNS.md`/`CHANGELOG.md` et assemblage/vérification de l'archive `NoahMP_HyMAP_H8_H12_Final_Evaluation.zip`.
