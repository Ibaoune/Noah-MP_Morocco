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

## Mise à jour 2026-12-03 (H8.3–H12 Final : sécurisation, lancement SLURM & corrections H8.2/H10)

- **00:11–00:19** : Audit bit à bit config `SPINUP_OPL`/`OPL_noirr_2016_2020`/template H8.3 (`Irrigation scheme: "none"` ajouté → parité 100 %), vérification complète des forçages `MERRA-2` & `IMERG V07B` 2005–2020, `sbatch` + `postproc_env` vérifiés sur nœud de calcul. Création de `validate_h83_year.py`, `validate_h83_spinup.py` et durcissement de `chain_h83_scheme.py` (`--dependency=afterok`, anti-doublon, anti-écrasement, copie atomique SHA256, registre JSON/CSV).
- **00:20–00:25** : Incident initial `ExitCode 127` (`set -u` avant `source arch/arch_toubkal.env` → `LD_LIBRARY_PATH` sous `lmod`) détecté en 5 s ; annulation propre, correction `set -eo pipefail`, auto-test réussi de `validate_h83_year.py` sur `SPINUP_OPL 2015`, et resoumission complète des **51 jobs** (`R2_SIMTOP` `8479251`–`8479267`, `R3_SCHAAKE96` `8479268`–`8479284`, `R4_BATS` `8479285`–`8479301`). Les 3 jobs `2005` avancent en parallèle (~2 h/an).
- **00:26–00:40** :
  - **H8.2 corrigé sans nouveau run (`Job 8479322`, `h8_2_restart_balance.py`) :** fermeture volumique exacte par stocks instantanés de restarts (`0,000–0,002 %` sur `kinematic`, `0,023–0,036 %` sur `H3_INER_FP1`, `2,61–6,95 %` confirmé sur `H3_INER_FP2`) + classification débits inverses admissibles vs invalides (`H8_2_D1b`, `H8_2_D1c`).
  - **H10 exploratoire 2018 corrigé (`h10_multicriteria_pareto.py`) :** MAE journalière JJAS vs erreur moyenne, médiane erreurs pics vs erreur ratio médian, `Qsb/(Qs+Qsb)` explicite annuel/saisonnier (`37,9–69,6 %` annuel à LC au lieu de `93–97 %` JJA), robustesse Pareto `9/9` confirmée sur `{SIMTOP, Schaake96, BATS}` sans désigner de vainqueur définitif.
  - **Pipeline aval chaîné (`afterok`) :** remappage 4 schémas 2015–2020 (`8479372`, testé `max_diff = 0,0` vs remap historique) → 8 routages harmonisés `coldstart 2015-01-01` (`8479373`–`8479376` `HyMAP-2 L0`, `8479377`–`8479380` `HyMAP-3 FP1`) → évaluation finale H9/H10 4 schémas (`8479547`).
- **00:41–00:45** : Actualisation de l'ensemble des 10 documents et assemblage/audit de `NoahMP_HyMAP_Multiyear_2016_2020_Final.zip`.

## Suivi 2026-12-03 01:07 (contrôle rapide des 61 jobs SLURM — aucune modification)

- **Progression des 3 chaînes Noah-MP :** `8479251` (`R2_SIMTOP`), `8479268` (`R3_SCHAAKE96`), `8479285` (`R4_BATS`) toutes en `RUNNING` (`00:41:48` écoulées), alignées à **`2005-04-20 08:15–08:45`** (~30 % de 2005, rythme ~2h15/an → ~36 h total).
- **Dépendances aval :** **`0` job bloqué (`NONE_BLOCKED`)** — exactement `3 RUNNING` + `58 PENDING (Dependency)` pour les 61 jobs H8.3–H10. Aucune reprise ni modification nécessaire.
- **`VALIDATED_YYYY.json` & restarts :** `0` `VALIDATED_YYYY.json` encore émis (segment `2005` en cours, fin attendue ~02h30) ; restarts intermédiaires `20050102..20050420` écrits normalement (`88 Mo/mois`).
- **Smoke-tests H9/H10 (2018, 4 schémas) :** **`8479520`** (`h9f_smoke`, `COMPLETED`, 11m19s, `ExitCode 0:0`, résidus bilan instantané `0,41–0,44 mm/an` R2–R4) et **`8479546`** (`h9h_smoke`, `COMPLETED`, 53s, `ExitCode 0:0`, front Pareto `{SIMTOP, SCHAAKE96, BATS}` reproduit sans erreur). Pipeline aval `8479547` validé de bout en bout.
- **Audit couverture temporelle réelle IMERG 2005–2020 & comportement LIS :**
  - Lacune majeure en spin-up `2007` : `1 230` créneaux 30 mn manquants (`7,021 %`), dont une coupure continue de `589,5 h` (`24,6 j`, `2007-12-07 10:30` → `2007-12-31 23:30`).
  - Lacunes récurrentes `2010–2020` : `47` créneaux (`23,5 h`) manquants chaque `31 décembre` (`00:30–23:30 UTC`), soit `0,268 %–0,359 %` par an (`50` créneaux en 2018).
  - **Traitement effectif vérifié (`read_imerg.F90:L104–108` + `timeinterp_imerg.F90:L69–75` + `Blending: overlay`) :** LIS émet `[WARN] Missing IMERG precipitation data`, affecte `LIS_rc%udef` (zéro mise à zéro artificielle) et bascule automatiquement en **repli `MERRA-2` (`overlay`)** de manière strictement identique pour les 4 schémas (`SIMGM`, `SIMTOP`, `Schaake96`, `BATS`).

## Suivi 2026-12-03 11:25 (bilan d'avancement des 61 jobs SLURM — fonctionnement nominal)

- **État global des 61 jobs H8.3–H10 :** **`12 COMPLETED` (`ExitCode 0:0`) + `3 RUNNING` + `46 PENDING (Dependency)`**, **`0` erreur, `0` blocage (`NONE_BLOCKED`)**.
- **Avancement synchrone des 3 chaînes (`R2_SIMTOP`, `R3_SCHAAKE96`, `R4_BATS`) :**
  - Années de spin-up terminées, validées (`4/11` `VALIDATED_2005..2008.json`) et restarts annuels SHA256 archivés (`4/4`) : **`2005`, `2006`, `2007`, `2008`**.
  - Segment en cours : **`2009`** (`8479255`, `8479272`, `8479289`), date simulée au **`18/10/2009 09:00–09:15`** (R2/R3) et **`17/10/2009 23:15`** (R4), soit **`43,6 %`** du spin-up `2005–2015` (`30,0 %` du cycle complet `2005–2020`).
  - Temps calcul cumulé : **`10h57m`** (`~2h17m/an` mesuré).
  - Estimations (à rythme constant `2,30 h/an`) : fin du spin-up `2015` + porte vers le **`2026-12-04 ~01h45`**, fin de la production `2016–2020` vers le **`2026-12-04 ~13h15`**, fin complète chaîne aval (`remap` + 8 routages + éval `8479547`) vers le **`2026-12-04 ~14h50`**.

## Suivi 2026-12-05 12:15 (ACHÈVEMENT COMPLET — 61/61 JOBS SLURM `COMPLETED`, `ExitCode 0:0`)

- **État global des 61 jobs SLURM H8.3–H10 :** **`61 / 61 COMPLETED` (`ExitCode 0:0`)**, **`0` erreur, `0` blocage, `0` job restant en file**.
- **Chaînes Noah-MP `2005–2020` (`R2_SIMTOP`, `R3_SCHAAKE96`, `R4_BATS`) :**
  - **`11/11` années de spin-up (`2005–2015`) terminées et validées** (`100 %`, fin réelle `2026-12-04 02:07:45`), `11/11` restarts annuels SHA256 archivés, **`SPINUP_GATE_SUMMARY.json = PASS`** pour les 3 schémas (`25,6 h` de calcul spin-up par schéma).
  - **`5/5` années de production (`2016–2020`) terminées et validées** (`100 %`, fin réelle `2026-12-04 13:58` pour R2/R3 et `15:49` pour R4 ; `37,4–39,3 h` de calcul cumulé `2005–2020` par schéma), `5/5` restarts annuels archivés.
- **Chaîne aval harmonisée :**
  - Remappage 4 schémas `2015–2020` (`8479372`) : **`COMPLETED`** (`3m56s`, `2026-12-04 15:53`).
  - 8 routages communs `coldstart 2015-01-01` (`8479373`–`8479380` : 4 `HyMAP-2 L0` + 4 `HyMAP-3 FP1`) : **`8/8 COMPLETED`** (fin `2026-12-04 17:40`).
  - Évaluation finale 4 schémas H9 + H10 `2016–2020` (`8479547`) : **`COMPLETED`** (`1h15m36s`, fin **`2026-12-04 18:57:20`**) → 15 tables `H9F_*`/`H9H_*` + `H10_final_matrix_2016_2020.csv` + `H10_final_pareto_2016_2020.csv`.

## Clôture scientifique finale 2026-12-05 13:20 (H9–H12 TERMINÉ)

- **Post-traitement complémentaire (`h9_h12_final_exploitation.py`, aucune simulation relancée) :**
  - Job SLURM de post-traitement `8511396` : a généré les 5 tables lourdes (`H8_3_spinup_comparative_4schemes_2005_2015.csv`, `H8_3_continuity_spinup_to_prod_2016.csv`, `H9F_ET_components_and_QsQsb_basins_2016_2020.csv`, `H9F_ET_vs_WaPOR_2018_2020_4schemes.csv`, `H9F_SM1_vs_ESACCI_ASCAT_2016_2020_4schemes.csv`), puis annulé proprement à `33/45 min` après identification du goulot d'étranglement sur la décompression de 54 archives globales brutes `Copernicus LAI 300 m` (`2,01 Go`/décade, `0` décade valide).
  - Finalisation légère locale : `H9H_flood_events_2016_2020_daily.csv` (20 crues majeures isolées × 8 routages), `H10_pareto_robustness_full_2016_2020.csv` (32 combinaisons), 12 figures principales (`F01`–`F12`, PNG 300 dpi + PDF) et figures supplémentaires (`FS01`–`FS04`, incl. figures clés H8.2).
- **Découvertes majeures consolidées (`2016–2020`) :**
  1. Origine exacte du résidu WB de `SIMGM` (`−1,88` à `−5,86 mm/an`, cumul `−21,35 mm` vs `−2,0 mm` `R2–R4`) prouvée : **arrondi IEEE-754 `float32` sur `WA ≈ 4 800 mm`** (`half-ULP = 0,000244 mm/pas`).
  2. **Hors `2018` (`2016/2017/2019/2020`), `BATS` domine strictement `SIMTOP`** ; fréquences Pareto sur 32 combinaisons : **`Schaake96` `32/32`**, **`BATS` `31/32`**, `SIMTOP` `22/32`, `SIMGM` `13/32`. Sélection révisée (sans préférence aveugle pour `SIMTOP`) : binôme complémentaire **`BATS` + `Schaake96`**, `SIMTOP` compromis volumique 5 ans (`19,2 %`), `SIMGM` archive historique DA.
  3. **Échec universel des récessions sous `HyMAP-3 FP1` (`2016–2020`) :** `< 50 %` pour les 4 schémas (`27,6 %–47,9 %`) vs `53,4 %–71,2 %` sous `HyMAP-2 L0`.
  4. **Inversion universelle ET vs `WaPOR v3` (`2018` `+22/+34 %` → `2019–2020` `−14/−21 %`)** sur les 4 schémas.
- **Livrables actualisés :** ensemble des 11 documents (`H8_3`, `H9`, `H10`, `H11`, `H12` avec 12 Q&A + registre 10 hypothèses, `NOAHMP_HYMAP_REFERENCE_CONFIGURATION`, `PAPER_HYDROLOGY_OUTLINE` + abstract anglais, `H8_H12_HANDOFF`, `H8_H12_PROGRESS_LOG`, `RUNS`, `CHANGELOG`) + archive finale reconstruite et vérifiée **`NoahMP_HyMAP_Multiyear_2016_2020_Final.zip`**.
