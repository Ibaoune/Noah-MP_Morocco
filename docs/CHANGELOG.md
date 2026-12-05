# Historique des Décisions Techniques et Journal des Modifications (CHANGELOG)

Ce document retrace l'historique chronologique des arbitrages scientifiques, des corrections d'anomalies et des évolutions d'infrastructure du projet **NoahMP_Morocco**.

---

## Chronologie des Jalons et Décisions

### 1. Correction de l'erreur de domaine CDF et archivage (Fin Octobre 2026)
* **Contexte** : La première simulation d'assimilation avec CDF matching (`DA_cdf`) montrait des incohérences d'assimilation et des ajustements anormaux.
* **Diagnostic** : Les fichiers NetCDF de CDF matching (`smap_cdf.nc`) avaient été générés par LDT sur une grille nationale couvrant l'ensemble du territoire marocain, au lieu d'être restreints au domaine effectif de modélisation **NorthMor** (181 × 121 = 21 901 points, longitude [-10.0, -1.0], latitude [30.0, 36.0]). Cette divergence de domaine faussait la correspondance d'indice 1D `ngrid` des points continentaux entre LDT et LIS.
* **Actions correctives** :
  1. *Archivage strict* : Le run complet de 60 mois affecté ainsi que ses tables dérivées ont été déplacés et sanctuarisés dans `experiments/NorthMor/matrix_2016_2020/_ARCHIVE_WRONG_CDF_DOMAIN/` afin de garantir une traçabilité expérimentale totale.
  2. *Génération de la CDF NorthMor* : Recalcul propre des CDF d'observations SMAP (`smap_obs_cdf_NorthMor.nc`) et de modèle Open Loop (`noahmp_model_cdf_NorthMor.nc`) sur la grille stricte NorthMor (16 030 points de terre).
  3. *Mise en place d'un garde-fou spatial* : Création du script bloquant `check_cdf_domain.py`, intégré dans le script de soumission SLURM de chaque job mensuel de `chain_da.py`. Ce script vérifie avant le lancement de LIS que `ngrid == 16030`, que les dimensions sont strictement identiques, et que le `LANDMASK` ne présente aucun pixel divergent.

### 2. Recalcul et complétion de la simulation de production `DA_cdf_noirr_2016_2020` (Novembre 2026)
* Exécution complète de la chaîne daisy-chain mois par mois couvrant les 60 mois de la période 2016-01 à 2020-12 (20 membres d'ensemble).
* Validation spatiale réussie avec 0 pixel d'écart sur le masque terre et une reproductibilité numérique contrôlée.

### 3. Mesure de l'effet du seuil de flétrissement du QC (`lisf_nowilt`) (Fin Octobre 2026)
* Une version modifiée du code source de LIS (`src/lisf_nowilt`, patch [`patches/lisf_nowilt_qc_wilting.patch`](../patches/lisf_nowilt_qc_wilting.patch)) a été compilée afin de **mesurer l'effet du seuil de flétrissement du QC** dans le module de contrôle qualité des observations SMAP (`noahmp401_qc_soilmobs.F90`).
* Une simulation de test sur 2 mois (`DA_nocdf_TEST_nowilt`, juillet–août 2018) a été exécutée.

### 4. Structuration, assainissement et documentation du workspace (Novembre 2026)
* Sanctuarisation des runs de production (`SPINUP`, `OPL_noirr_2016_2020`, `DA_nocdf_noirr_2016_2020`, `DA_cdf_noirr_2016_2020`, `CDF/`).
* Regroupement propre des expériences de test dans `matrix_2016_2020/tests/` et des expériences futures dans `matrix_2016_2020/planned/`.
* Rangement des journaux de batch épars dans `CDF/logs/` et des fichiers de travail `.bak` dans `_bak/`.
* Écriture d'une suite documentaire complète (`README.md`, `docs/RUNS.md`, `docs/DATA.md`, `docs/CHANGELOG.md`).
* Suspension formelle des tâches relatives au binaire instrumenté et à l'open loop d'ensemble 2018.

---

## Notes Techniques

Cette section rassemble les spécificités factuelles du code LISF et du modèle Noah-MP identifiées au cours des audits :

1. **Définition de la variable `spread` dans les fichiers EnKF `*_spread.nc`** :
   Dans les fichiers EnKF `*_spread.nc` générés par LIS, la variable nommée `spread` correspond factuellement à l'**étendue d'ensemble** (valeur maximale moins valeur minimale : $\text{max} - \text{min}$), et **non à l'écart-type** ($\sigma$) des membres de l'ensemble.

2. **Calcul des incréments d'analyse (`*_incr.nc`)** :
   Les champs d'incréments d'assimilation enregistrés dans les fichiers `*_incr.nc` sont calculés immédiatement à la sortie du filtre EnKF, **avant** l'application des contrôles de validité physique et de saturation/flétrissement effectués dans la routine `noahmp401_setsoilm.F90`. En conséquence, un incrément mathématiquement calculé peut être tronqué ou corrigé par le modèle terrestre lors de la mise à jour effective des profils d'humidité du sol.

3. **Condition de rejet par le contrôle qualité (QC) au point de flétrissement** :
   Dans la routine `noahmp401_qc_soilmobs.F90`, le test de rejet des observations d'humidité du sol s'appuie sur la condition `(smobs(t) - smcwlt_obs(t) < 0.02)`. La valeur de `smcwlt_obs` (teneur en eau au point de flétrissement) n'est pas constante spatialement : elle **dépend directement de la classe de texture du sol** (STATSGO) définie pour chaque point de grille.

---

## Travaux à Prévoir / À Faire

1. **Jeu de données Parquet XAI (`monthly_pixel_dataset_2016_2020_static.parquet`)** :
   Le fichier `IA_SM_assim/data/processed/monthly_pixel_dataset_2016_2020_static.parquet` (dépôt XAI) a été construit avant le 31/10 : s'il contient des données DA-CDF, il vient de l'ancienne CDF et devra être reconstruit. *(Ne pas toucher au dépôt IA_SM_assim depuis ce projet).*


### 5. Préparation de la matrice de sensibilité 2018 (Novembre 2026)
* **Contexte** : Audit SMAP / Noah-MP sur les dynamiques de ressuyage post-pluviale et le lien avec le débit de base.
* **Mise en place de `matrix_2016_2020/sensitivity_2018/`** :
  1. *Étape B (Physique de résistance de surface)* :
     - Préparation de deux runs OL horaires déterministes sur 2018 (`OL_ctrl_hourly_2018` avec `OPT_RSF=1` et `OL_rsf2_hourly_2018` avec `OPT_RSF=2` Sellers 1992).
     - Table `shared/MODEL_OUTPUT_LIST_hourly.TBL` configurée avec `timeAvgOpt=2` pour extraire instantané et moyenne pour l'humidité des 4 couches, ET totale, ECanop, TVeg, ESoil, Qs, Qsb.
     - Script de validation `verify_reproduce_opl.py` pour garantir la stricte cohérence avec `OPL_noirr`.
  2. *Étape C (Assimilation sans filtre de flétrissement)* :
     - Préparation de `DA_nocdf_nowilt_2018` sur l'année 2018 entière avec 20 membres d'ensemble, utilisant le binaire `lisf_nowilt` et initialisé au départ des restarts exacts de production (surface et perturbations).
     - Préparation du pipeline de routage hydrodynamique HyMAP2 (`routing_DA_nocdf_nowilt_2018`) avec script de remapping automatique du ruissellement vers la grille 180×120 et restart au 2018-01-01.
  3. *Documentation du code* :
     - Analyse et consignation de la logique de troncature d'état dans `noahmp401_setsoilm.F90` démontrant que le plancher EnKF est universellement à `MIN_THRESHOLD = 0.02`, confirmant que la levée du filtre d'observation suffit à permettre à SMAP de corriger le modèle sous SMCWLT.
  4. *Point d'arrêt strict* :
     - Aucun job SLURM soumis avant validation explicite de l'utilisateur.

### 6. Programme Hydrologique de Référence H0–H7 sous HyMAP-3 Standard (Décembre 2026, branche `hydro-ref-hymap3`)
* **Phases H0–H3 clôturées :** Inventaire (H0), qualification technique de HyMAP-3 standard `src/lisf/lis/LIS` (H1), benchmark routeurs H2-L1 / H2-L0 / H3-STD sous SIMGM (H2), et formalisation du protocole multi-processus dans `docs/H3_EVALUATION_PROTOCOL.md` (H3). Confirmation de l'identité bit à bit entre `OL_R1_SIMGM` et `OPL_noirr_2016_2020` sur 731 j (permettant la réutilisation directe de `benchmark_h2_hymap3_standard` pour R1) et correction du chemin de sortie de l'ébauche `lis_hymap3_noahmp_r1_simgm.config`.
* **Phase H4 (Routage HyMAP-3 & Forçages) :**
  - Exécution réussie des trois routages HyMAP-3 manquants (`8473133` SIMTOP, `8473134` Schaake96, `8473135` BATS ; 730 fichiers HIST, 25 restarts, 0 NaN, fermeture volumique $< 0{,}002\%$).
  - Audit forçages H4.2 (`8473169`) : correction factuelle établissant que le fichier ECMWF partagé est **ERA5 (`0.25°`)** et non ERA5-Land ; constat d'absence de pluviomètres ABH en 2018 (archive limitée à 2014) ; mise en évidence d'un déficit IMERG de −16 à −20 % à Sidi Jabeur et d'une divergence orographique de 200–350 mm/an entre MSWEP et ERA5 dans le Moyen Atlas.
* **Phases H5–H6 (Multivariable & Physique Noah-MP, job `8473334`) :**
  - Audit code source `module_sf_noahmplsm_401.F90` et `NoahMP401_main.F90` démontrant que `WA` (`GWS_tavg`) est figé/fantôme hors SIMGM et `ZWT` figé hors SIMGM/SIMTOP, et expliquant que le faible $Q_{sb}$ estival de Schaake96 provient du facteur `SLOPE = 0.1` sur `QDRAIN` (sa couche 4 étant la plus humide des 4 schémas !).
  - Bilans hydriques exacts par restarts instantanés ($|\epsilon| < 0{,}15\%$ pour R2–R4), préservation totale de `SM1` vs SMAP/ESA CCI/ASCAT, réduction du biais d'ET par BATS puis SIMTOP face à GLEAM v4.3a et WaPOR v3.
* **Phase H7 (Hydrométrie, Pareto & Robustesse HyMAP-2/HyMAP-3, job `8473335`) :**
  - Évaluation complète sur les 8 stations principales (2 journalières Bouregreg, 6 mensuelles Sebou), incluant `KGE_wet`, `KGE_P75/P90/P95`, événements mars–avril, étiages JJAS/JJA (`Q95_exc`, assecs), récessions ($\tau_{\text{fast}}/\tau_{\text{slow}}$, Brutsaert–Nieber) et analyse de dominance de Pareto sans score pondéré.
  - **Découverte critique H7.7 :** Si les volumes annuels (`PBIAS`) et le classement mensuel du Haut Sebou (`BATS > SIMTOP > Schaake96 > SIMGM`) sont 100 % robustes entre HyMAP-2 et HyMAP-3, le stockage en plaine d'inondation d'HyMAP-3 (`503`–`1 082 Mm³`) écrête de −53 % à −76 % les pics journaliers du Bouregreg et inverse le classement journalier à Lalla Chafia (`ΔKGE` jusqu'à −0,51).
* **Décisions et reprise H8 :** Présélection de **`SIMTOP (R2)`** et **`BATS (R4)`** comme candidats prioritaires (avec `Schaake96` en référence étiage et `SIMGM` baseline). **Priorité P0 en entrée de H8 :** diagnostiquer le laminage en plaine d'inondation HyMAP-3 dans le Bouregreg (`floodplain=0 vs 1`), avant les spin-ups dédiés et les runs pluriannuels 2016–2020. Livrables complets dans `docs/H4_H7_NOAHMP_HYDROLOGICAL_EVALUATION_2018.md`, `docs/H4_H7_SCIENTIFIC_SYNTHESIS.md` et `NoahMP_HyMAP3_H4_H7_Evaluation_2018.zip`.

### 7. Phase H8.1 — Sensibilité HyMAP-3 à la dynamique des plaines d'inondation (`floodplain=0` vs `1`, Décembre 2026)
* **Audit code Fortran compilé (`HYMAP3_router` vs `HYMAP2_router`) :**
  - Démonstration exacte que `HYMAP3_calc_fldstg_lev` (`HYMAP3_model_core.F90:L265–275`) est appelé **inconditionnellement** pour `floodflag=0` et `1` : l'option `0` (`HYMAP3_no_floodplain_flow`, `HYMAP3_modelMod.F90:L685–708`) annule uniquement l'écoulement longitudinal en plaine (`fldout=0`, `fldvel=0`), transformant la plaine en réservoir latéral statique sans supprimer le débordement.
  - Confirmation que `Streamflow_tavg` inclut déjà `rivout_chenal + fldout_plaine` (`HYMAP3_model.F90:L290`), et explication exacte de l'écart HyMAP-3 vs HyMAP-2 (`fldwth=(fldare-rivare)/rivlen`, `flddph1=flddph` dans `HYMAP3_calc_fldstg_lev` vs `fldwth=fldare/rivlen`, `flddph1=fldsto/fldare` dans `HYMAP2_calc_fldstg`, combiné aux anomalies LDT `HYMAP_river_height=0,50 m`, `HYMAP_river_roughness=0,1042 > fldman`, `fldhgt[L1]=40–67 m`).
* **Exécution des 4 routages `FP0` (`coldstart` 2017–2018, 16 MPI, `linres=0`, `kinematic`) :** Jobs SLURM `8475923` (`SIMGM_FP0`), `8475924` (`SIMTOP_FP0`), `8475925` (`SCHAAKE96_FP0`), `8475926` (`BATS_FP0`), tous terminés (`ExitCode 0:0`, 730 HIST / 25 RST / 0 NaN, $\max|\text{FloodQ}|=0{,}000\text{ m}^3/\text{s}$, fermeture volumique $|\epsilon| \le 0{,}005\%$).
* **Résultats scientifiques (Job analyse `8476332`, 1m07s) :**
  - `FP0` provoque une explosion de `FloodStor` ($\times 5$–$8$ en fin 2018 sur NorthMor, jusqu'à `7 115 Mm³` pour BATS en fin d'année, pic à `9 557 Mm³`, et `412 Mm³` dans une seule maille du Gharb), accentue l'écrêtage des crues du Bouregreg (`−11 %` à `−41 %`), allonge les retards de `+2` à `+6 j`, aggrave les MAE estivaux JJAS (`+0,08` à `+1,21 m³/s`) et ralentit les récessions, tout en laissant le Haut-Sebou quasi insensible.
  - Décision : **écarter `floodplain=0`**, conserver `floodplain=1` et les 4 schémas Noah-MP, et proposer **H8.2** (géométrie LDT `rivhgt`/`rivman` sur copie dédiée + `local inertia`/`floodplain=2`). **H8.2 non lancé.**
* **Livrables :** `docs/H8_1_FLOODPLAIN_SENSITIVITY.md`, `experiments/NorthMor/h8_1_floodplain/` (12 tables CSV `H8_1_4A..4E_*.csv`, 7 figures `H8_1_F1`–`H8_1_F7` PNG 300 DPI + PDF) et archive vérifiée `NoahMP_HyMAP3_H8_1_Floodplain_Sensitivity.zip`.

### 8. Finalisation scientifique H8.2–H12 (Décembre 2026, branche `hydro-ref-hymap3`)
* **Phase H8.2 (Provenance LDT, sensibilités HyMAP-3 & décision routeur) :**
  - Preuve binaire par binaire (`H8.2-A`) de zéro erreur LDT : le plancher `rivhgt=0,50 m` et le plafond `rivman=0,10416` sur 99,94 % des mailles ainsi que le rétrécissement `rivwth_merged` (2,5×–6×) proviennent des lois allométriques globales appliquées aux faibles `Qref` semi-arides.
  - Exécution de 10 runs HyMAP-3 isolés (Vague 1 : `8476876`–`8476877`, `8476890`–`8476893` ; Vague 2 : `8478846`–`8478849`) et évaluation finale (`8478869`) : `KINE_HGT` (−60 % à −73 % `FloodStor`) et `KINE_MAN` (−48 % `FloodStor`, `LC KGE SIMTOP=+0,437`) confirment le rôle conjoint des deux paramètres ; `local inertia FP1` aggrave le stockage (`fslpmax=1e-5`) et `local inertia FP2` échoue totalement (`Q=0`, erreur masse `2,6–6,9 %`).
  - Décision transparente : double référence (**`HyMAP-2 linres=0`** hydrométrique comparative provisoire + **`HyMAP-3 kinematic FP1`** technique sur LDT original) + note technique en anglais pour Augusto Getirana (`docs/AUGUSTO_HYMAP_TECHNICAL_NOTE.md`, non envoyée).
* **Phase H8.3 (Spin-ups & multi-annuel 2016–2020) :** Démonstration directe des états actifs vs fantômes sur `R1–R4`, convergence 11 ans de `SPINUP_OPL`, et préparation vérifiée (dry-run) des chaînes SLURM autonomes `2005–2020` (`experiments/NorthMor/h8_3_multiyear_ref/`).
* **Phase H9 (Multi-annuel 2016–2020, Job `8476984`) :** Classification climatologique MSWEP 1981–2020 (`2018` au 92,5e centile vs `2017/2019/2020` secs), validation 5 ans `OPL_noirr_2016_2020` (GLEAM, WaPOR 2018–2020, SMAP D8 9 km `r=0,88` LC, GRACE `r=0,70`), et démonstration sur 10 stations ABH de la compensation d'erreurs de `SIMGM` (`+130 %` en 2019–2020) et de la permanence du déficit du Haut-Sebou (`−56 %` à `−84 %`).
* **Phases H10–H12 :** Front de Pareto invariant sur 3 routeurs (`{SIMTOP, Schaake96, BATS}`, `SIMGM` dominé mais conservé référence DA), recommandation provisoire **`SIMTOP` (principal) + `Schaake96` (secondaire étiages)**, diagnostics H11 (forçages Sebou, `SLOPE=0,10` via `GENPARM.TBL`, processus non représentés, protocole Faster), synthèse H12, plan d'article (`docs/PAPER_HYDROLOGY_OUTLINE.md`), handoff (`docs/H8_H12_HANDOFF.md`) et archive consolidée vérifiée `NoahMP_HyMAP_H8_H12_Final_Evaluation.zip`.

### 9. Sécurisation & lancement H8.3 (2005–2020), corrections H8.2/H10 et pipeline aval H9/H10 (3 décembre 2026)
* **Sécurisation et lancement des 3 chaînes longues H8.3 (`R2_SIMTOP`, `R3_SCHAAKE96`, `R4_BATS`) :**
  - Parité bit à bit du template vérifiée (`Irrigation scheme: "none"` ajouté), complétude des forçages `MERRA-2` & `IMERG V07B` 2005–2020 confirmée, `validate_h83_year.py` (auto-testé OK sur `SPINUP_OPL 2015`) + porte scientifique spin-up `validate_h83_spinup.py` + chaînage robuste `--dependency=afterok` + registre persistant `h83_job_registry.csv/.json`.
  - Incident initial `ExitCode 127` (`set -u` avant `lmod`) corrigé immédiatement ; 51 jobs Noah-MP soumis et vérifiés en exécution (`8479251`–`8479301`), suivis automatiquement du remappage (`8479372`), des 8 routages communs `coldstart 2015-01-01` (`8479373`–`8479380` : `HyMAP-2 L0` & `HyMAP-3 FP1`) et de l'évaluation H9/H10 4 schémas (`8479547`).
* **Corrections sans nouvelles simulations (Section 3) :**
  - **H8.2 (`Job 8479322`) :** fermeture volumique recalculée sur stocks instantanés de restarts (`≤ 0,002 %` sur toutes les configurations `kinematic`, `0,023–0,036 %` sur `H3_INER_FP1`, `2,61–6,95 %` confirmé sur `H3_INER_FP2`) et distinction débits inverses admissibles vs invalides (`H8_2_D1b`/`D1c`).
  - **H10 exploratoire 2018 :** distinction MAE journalière JJAS vs erreur moyenne, médiane erreurs pics vs erreur ratio médian, calcul explicite de la part annuelle et saisonnière `Qsb/(Qs+Qsb)` (`37,9 %–69,6 %` annuel à LC), confirmation de l'invariance Pareto `9/9` sur `{SIMTOP, Schaake96, BATS}` sans désignation prématurée de vainqueur définitif.
* **Livrables :** 10 rapports/journaux actualisés, scripts `h9_surface_4schemes.py`, `h9_hydrometry_4schemes.py`, `h10_final_4schemes_2016_2020.py`, `h8_3_prepare_routing.py` et archive vérifiée `NoahMP_HyMAP_Multiyear_2016_2020_Final.zip`.

### 10. Clôture scientifique H9–H12 — Exploitation pluriannuelle définitive 2016–2020 (5 décembre 2026)
* **Achèvement intégral des 61 jobs SLURM H8.3–H10 (`61/61 COMPLETED`, `ExitCode 0:0`, fin `2026-12-04 18:57:20`) :**
  - `R2_SIMTOP`, `R3_SCHAAKE96`, `R4_BATS` : `11/11` spin-ups `2005–2015` + `3/3` portes scientifiques **`PASS`** + continuité `2015→2016` (`ΔSMC_L4 ~ −3×10⁻⁵ m³/m³`) + `5/5` productions `2016–2020` + remappage `2015–2020` (`8479372`, `0` flux négatif) + 8 routages harmonisés `coldstart 2015-01-01` (`8479373`–`8479380`) + évaluation finale `8479547`.
* **Extensions post-traitement et découvertes scientifiques majeures (zéro nouvelle simulation) :**
  - Preuve Fortran & IEEE-754 de l'origine du résidu de bilan hydrique de `SIMGM` (`−1,88` à `−5,86 mm/an`, cumul `−21,35 mm`) : arrondi `float32` sur `WA ≈ 4 800 mm` (`half-ULP = 0,000244 mm/pas`) vs `≤ 0,43 mm/an` pour `R2–R4`.
  - Extensions 4 schémas `2016–2020` : composantes ET, `WaPOR v3` (`2018–2020`, inversion universelle `+22/+34 % → −14/−21 %`), `ESA CCI v08.1` (`r = 0,947` domaine, biais négatif), `ASCAT SWI_005` (`r = 0,85` LC, `0,11` Azzaba), 20 crues majeures isolées, robustesse Pareto sur **32 combinaisons**.
  - Révision factuelle de la sélection Open-Loop : **hors `2018`, `BATS` domine strictement `SIMTOP`** (`Schaake96 32/32`, `BATS 31/32`, `SIMTOP 22/32`, `SIMGM 13/32`). Adoption du **binôme complémentaire `BATS` (principal) + `Schaake96` (étiages/sécheresses)**, avec `SIMTOP` en compromis volumique 5 ans (`19,2 %`) et `SIMGM` en archive historique DA, routés sous `HyMAP-2 linres=0` (`HyMAP-3 FP1` échoue `< 50 %` récessions pour les 4 schémas).
  - Transparence LAI : `MODIS_MCD15A2H` vide et `Copernicus LAI 300 m` incomplet (`2019` absent, `0` décade extraite des archives globales brutes `2,01 Go`) → intercomparaison stricte des 4 schémas conservée.
* **Livrables finaux :** 11 documents actualisés et alignés, 12 figures principales (`F01`–`F12`) + figures supplémentaires (`FS01`–`FS04`) en PNG 300 dpi et PDF, archive définitive vérifiée `NoahMP_HyMAP_Multiyear_2016_2020_Final.zip`. Zéro écriture Git.
