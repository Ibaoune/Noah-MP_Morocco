# H9 — Évaluation hydrologique multi-annuelle (2016–2020)

**Date :** 2 décembre 2026  
**Branche Git :** `hydro-ref-hymap3`  
**Script reproductible :** `experiments/NorthMor/h9_multiyear/scripts/h9_multiyear_analysis.py` (Job SLURM `8476984`, `COMPLETED`, 24 min 58 s, `ExitCode 0:0`).  
**Périmètre exact :**
- **H9.1 (Précipitations & climatologie) :** **COMPLET 2016–2020** (`IMERG V07B`, `MSWEP 1979–2020`, `ERA5`).
- **H9.2 (Multivariable ET/SM/GRACE) :** **COMPLET 2016–2020** pour la référence historique `OPL_noirr_2016_2020` (`R1 SIMGM`, 60 mois) ; les 4 schémas (`R1–R4`) sont évalués sur 2018 (H5 révisé), la généralisation 2016–2020 de `R2–R4` restant conditionnée à l'exécution des chaînes H8.3.
- **H9.3 & H9.4 (Hydrométrie ABH & robustesse temporelle) :** **COMPLET 2016–2020** sur les **10 stations ABH qualifiées** pour `R1 SIMGM` (`H2_L0` et `H2_L1`) ; comparaison multi-schémas et multi-routeurs sur 2018 (H8.2).

---

## 1. H9.1 — Précipitations multi-annuelles et classification hydroclimatique (2016–2020)

### 1.1. Classification objective sur la climatologie MSWEP 1981–2020 (`0,10°` commun)

Sur le support spatial strictement commun `IMERG ∩ MSWEP` (`0,10°`, domaine NorthMor) et `IMERG ∩ MSWEP ∩ ERA5` (`0,25°`), la moyenne climatologique MSWEP 1981–2020 est de **280,7 mm/an** (terciles : `T1 ≤ 237 mm`, `T3 ≥ 312 mm`). Les 5 années `2016–2020` couvrent un contraste hydroclimatique remarquable (`experiments/NorthMor/h9_multiyear/tables/H9_1_precip_domain_2016_2020_common_support.csv`) :

| Année | IMERG 0,10° (mm) | MSWEP 0,10° (mm) | Écart IM−MS (%) | IMERG 0,25° | MSWEP 0,25° | ERA5 0,25° | Écart 3 prod. (mm) | z-score MSWEP (81–20) | Centile clim. | Classe objective | Jours >1 mm (IMERG) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| **2016** | 275,9 | 277,8 | −0,7 % | 275,0 | 276,6 | 279,8 | 4,8 | −0,04 | 52,5 % | **Intermédiaire (T2)** | 63 |
| **2017** | 173,4 | 179,4 | −3,3 % | 172,8 | 178,3 | 180,4 | 7,7 | −1,47 | **2,5 %** | **Sèche extrême (T1)** | 45 |
| **2018** | 371,4 | 383,4 | −3,1 % | 369,9 | 381,8 | 398,3 | 28,4 | +1,49 | **92,5 %** | **Humide (T3)** | 105 |
| **2019** | 180,6 | 211,9 | **−14,8 %** | 179,8 | 210,8 | 217,4 | 37,5 | −1,00 | 17,5 % | **Sèche (T1)** | 51 |
| **2020** | 188,4 | 210,3 | **−10,4 %** | 187,4 | 208,9 | 214,3 | 26,9 | −1,02 | 12,5 % | **Sèche (T1)** | 55 |

**Enseignements majeurs :**
1. **L'année exploratoire 2018 est exceptionnellement humide (92,5e centile sur 40 ans)**, avec 105 jours pluvieux (>1 mm/j) contre 45 à 55 jours en 2017, 2019 et 2020. À l'inverse, **2017 (2,5e centile), 2019 (17,5e) et 2020 (12,5e)** forment une séquence sèche sévère.
2. **Divergence inter-produits croissante en années sèches :** à l'échelle du domaine, IMERG s'accorde très bien avec MSWEP en 2016–2018 (−0,7 % à −3,3 %), mais **sous-estime systématiquement MSWEP et ERA5 en 2019 (−14,8 %) et 2020 (−10,4 %)**.

### 1.2. Contraste bassinal Bouregreg vs Haut-Sebou (`H9_1_precip_basins_2016_2020.csv`)

- **Bouregreg (`Lalla Chafia`, `Sidi Jabeur`) :** IMERG concorde bien avec MSWEP/ERA5 en 2017–2018 à Lalla Chafia (−1,4 % à +4,0 %), mais accuse un **déficit marqué de −20 % à −37 %** en 2016, 2019 et 2020 (notamment à Sidi Jabeur : `238 mm` IMERG vs `379 mm` MSWEP en 2019).
- **Haut-Sebou / Moyen Atlas (`Azzaba`, `Ain Timedrine`, `Pont de Mdez`, `Dar El Hamra`, `Ait Khabbach`) :** **ERA5 dépasse systématiquement IMERG de +12 % à +58 % chaque année** (à Azzaba : `416–793 mm/an` ERA5 contre `280–576 mm/an` IMERG), créant un écart inter-produits orographique de **146 à 362 mm/an**. Ce signal multi-annuel confirme que l'incertitude de forçage pluviométrique en relief montagneux contribue de façon permanente (et non ponctuelle en 2018) au déficit d'écoulement du Haut-Sebou.

---

## 2. H9.2 — Évaluation multivariable 2016–2020 (`OPL_noirr_2016_2020`, SIMGM)

### 2.1. Bilan hydrique annuel (`H9_2_water_balance_simgm_2016_2020.csv`)

Sur NorthMor, `OPL_noirr_2016_2020` simule `ET/P = 74,4 %` (2016), `126,0 %` (2017, déstockage post-2016), `86,2 %` (2018), `116,3 %` (2019, déstockage post-2018) et `99,5 %` (2020). La part du drainage souterrain `Qsb / (Qs + Qsb)` reste élevée dans **toutes** les conditions climatiques (**54,6 % à 68,5 %**), culminant en années sèches (68,5 % en 2017, 66,4 % en 2019).

### 2.2. Évapotranspiration : contraste saison humide vs saison sèche (GLEAM v4.3a & WaPOR v3)

- **Face à GLEAM v4.3a (2016–2020, support commun strict `0,10°`, 4 109 mailles, `H9_2_et_gleam_2016_2020_simgm.csv`) :**
  - Le biais positif annuel (`+5,3 %` à `+23,7 %`, soit `+9,7` à `+59,1 mm/an`) provient **principalement de la saison humide Oct–Mai** (`+2,0 %` à `+33,8 %`, soit `+13,9` à `+46,8 mm` en 2016–2019), avec d'excellentes corrélations spatiales (`r = 0,78–0,89`).
  - En **saison sèche JJAS**, le biais est faible ou négatif les années normales/sèches (`−6,9 %` en 2016, `−4,2 %` en 2017, `+2,7 %` en 2019), et positif uniquement après un hiver très humide (`+16,0 %` en 2018) ou en fin de sécheresse (`+16,3 %` en 2020).
- **Face à WaPOR v3 AETI (2018–2020, facteur d'échelle lu depuis métadonnées GDAL `scale=1.0`, `H9_2_et_wapor_2018_2020_simgm.csv`) :**
  - En **2018 (humide)**, `OPL_SIMGM` surestime WaPOR (`+33,5 %` sur NorthMor, `+23,5 %` à Lalla Chafia).
  - En **2019 et 2020 (sèches)**, le signe **s'inverse** : `OPL_SIMGM` sous-estime WaPOR (`−13,7 %` et `−13,8 %` sur NorthMor ; `−31,4 %` et `−36,7 %` à Lalla Chafia), reflet combiné du déficit IMERG 2019–2020 et de l'irrigation/enracinement profond vus par WaPOR mais absents du run non irrigué (`crop=0`).

### 2.3. Humidité du sol SMAP SPL3SMP_E (2016–2020, support D8 natif EASE-2 9 km)

Sur les 5 années complètes (`H9_2_sm_smap_2016_2020_simgm_d8.csv`, filtrage QC bit0=0 et `0,02 ≤ θ ≤ 0,50`, mêmes pixels/dates valides avec couverture bassin ≥ 50 %), la cohérence temporelle est remarquablement stable entre métriques bassinales et médianes pixel par pixel :

| Zone (masque D8 strict) | Pixels EASE-2 | Jours valides | `r` moyenne bassin | Biais bassin (m³/m³) | `ubRMSE` bassin | `r` médian pixel | `ubRMSE` médian pixel |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **NorthMor (domaine)** | 5 214 | 922 | 0,727 | +0,0398 | 0,0314 | 0,426 | 0,0472 |
| **Bouregreg — Lalla Chafia** | 42 | 1 081 | **0,880** | +0,0077 | 0,0414 | **0,862** | 0,0431 |
| **Bouregreg — Sidi Jabeur** | 37 | 1 055 | **0,830** | +0,0180 | 0,0373 | **0,807** | 0,0407 |
| **Haut-Sebou — Azzaba** | 48 | 970 | **0,668** | +0,0356 | 0,0413 | **0,644** | 0,0452 |

### 2.4. Stock total d'eau GRACE/GRACE-FO (2016–2020)

Sur les **43 mois valides / 60** (lacune GRACE → GRACE-FO de 2017–2018 strictement préservée sans interpolation, `H9_2_grace_twsa_2016_2020_simgm.csv`), `OPL_noirr_2016_2020` reproduit le cycle interannuel régional d'anomalie de stock d'eau (TWSA) avec **`r = 0,698`** et **`RMSE = 18,2 mm`**.

---

## 3. H9.3 & H9.4 — Hydrométrie multi-annuelle (10 stations ABH) et robustesse temporelle

### 3.1. Audit exhaustif du réseau ABH 2016–2020

L'audit complet de `data/streamflow_clean/` clarifie définitivement le statut de chaque station :
- **2 stations journalières cœur (Bouregreg, 100 % couverture 2016–2020) :** `Lalla Chafia` (1 826 j), `Sidi Jabeur` (1 827 j).
- **6 stations mensuelles cœur (Haut-Sebou) :** `Azzaba` (60 mois), `Ain Timedrine` (60 mois), `Dar El Hamra` (60 mois), `Pont Ait Aissa` (60 mois, petit bassin 253 km²), `Pont de Mdez` (44 mois, 2016–août 2019), `Ait Khabbach` (44 mois, 2016–août 2019).
- **2 stations mensuelles secondaires 2016–2017 :** `El Mers` (Sebou/Masser, 20 mois), `Adamna` (Ksob semi-aride, 20 mois).
- **Exclusions documentées :** `b_a_loudah` et `b_s_cherif` présentent des séries **strictement identiques** (`max|ΔQ| = 0,000 m³/s`, `r = 1,0000` — doublon confirmé) ; `b_a_ziar` et `b_r_fathia` n'ont aucune coordonnée géographique.

### 3.2. Robustesse temporelle : 2016–2017 vs 2018 (humide) vs 2019–2020 (sec) (`H9_3_hydrometry_2016_2020_10stations.csv`)

Les résultats de `OPL_linres0_2016_2020` (`SIMGM`, `H2_L0`) démontrent pourquoi l'évaluation multi-annuelle change profondément l'interprétation obtenue sur la seule année 2018 (note : 2016–2017 et 2019–2020 sont évalués sans prétendre à une indépendance statistique absolue car les mêmes forçages et paramètres structurels y opèrent) :

| Station (fréquence) | 2016–2020 (KGE / PBIAS) | 2016–2017 (KGE / PBIAS) | 2018 explo. (KGE / PBIAS) | 2019–2020 sec (KGE / PBIAS) | PBIAS JJAS (2016–2020) | Diagnostic temporel |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Lalla Chafia** *(j)* | +0,156 / +4,1 % | +0,034 / −10,6 % | +0,079 / −17,9 % | **−0,499 / +130,4 %** | **+431,1 %** | Compensation d'erreurs : plancher `Qsb` SIMGM explose en années sèches |
| **Sidi Jabeur** *(j)* | −0,052 / −43,0 % | +0,032 / −21,9 % | −0,161 / −63,8 % | −0,037 / −18,3 % | **+119,0 %** | Déficit de crues chronique + étiage surestimé chaque été |
| **Azzaba** *(m)* | −0,263 / −77,6 % | −0,127 / −66,9 % | −0,306 / −86,2 % | −0,303 / −77,1 % | −71,0 % | Déficit structurel permanent (−67 % à −86 %) sur les 5 ans |
| **Ain Timedrine** *(m)* | −0,330 / −77,4 % | −0,090 / −64,9 % | −0,212 / −79,9 % | −0,480 / −83,9 % | −71,6 % | Idem Azzaba (bassin emboîté) |
| **Pont de Mdez** *(m)* | −0,216 / −58,1 % | −0,106 / −35,8 % | −0,288 / −75,9 % | +0,020 / −51,6 % | −64,9 % | Déficit persistant (sources karstiques amont) |
| **Dar El Hamra** *(m)* | −0,265 / −78,1 % | −0,173 / −66,6 % | −0,292 / −84,4 % | −0,301 / −80,4 % | −13,3 % | Déficit annuel stable malgré bon ordre de grandeur estival |
| **Ait Khabbach** *(m)* | −0,210 / +72,4 % | −2,257 / +314,6 % | −0,090 / −13,2 % | +0,141 / +34,9 % | +83,8 % | Surestimation forte en années sèches (drainage SIMGM) |
| **Pont Ait Aissa** *(m)* | −0,367 / −74,1 % | −0,383 / −64,5 % | −0,563 / −80,4 % | −0,256 / −78,9 % | −78,2 % | Petit bassin (253 km², 10 mailles) : sous-résolution + déficit karst |
| **El Mers** *(m, 16–17)* | −0,107 / −55,8 % | −0,107 / −55,8 % | NA | NA | −31,9 % | Cohérent avec le déficit général du Moyen Atlas |
| **Adamna** *(m, 16–17)* | −0,042 / +86,2 % | −0,042 / +86,2 % | NA | NA | **+280,9 %** | Bassin Ksob semi-aride : SIMGM surestime massivement l'étiage |

**Résultat décisif H9.4 :**
1. Le biais volumétrique presque nul de `SIMGM` à Lalla Chafia sur 5 ans (`+4,1 %`) est une **pure compensation d'erreurs** entre une sous-estimation des crues humides (`−17,9 %` en 2018) et une **explosion des débits en années sèches (`+130,4 %` en 2019–2020, `KGE = −0,499`, `+431 %` en JJAS)** due au drainage de nappe `WA` permanent.
2. Le déficit du Haut-Sebou (`−56 %` à `−84 %`) est **invariable d'une année sur l'autre** (`2016–2017`, `2018`, `2019–2020`), confirmant qu'il relève de facteurs structurels (précipitations orographiques + karst du Moyen Atlas) et non d'un artefact de l'année 2018.

---

## 4. Figures et tables produites

- Tables (`experiments/NorthMor/h9_multiyear/tables/`) : `H9_1_precip_domain_2016_2020_common_support.csv`, `H9_1_precip_basins_2016_2020.csv`, `H9_2_water_balance_simgm_2016_2020.csv`, `H9_2_et_gleam_2016_2020_simgm.csv`, `H9_2_et_wapor_2018_2020_simgm.csv`, `H9_2_sm_smap_2016_2020_simgm_d8.csv`, `H9_2_grace_twsa_2016_2020_simgm.csv`, `H9_3_hydrometry_2016_2020_10stations.csv`.
- Figures (`experiments/NorthMor/h9_multiyear/figures/`) : `H9_fig1_precip_interannual_2016_2020`, `H9_fig2_multivariable_2016_2020_simgm`, `H9_fig3_hydrographs_2016_2020_simgm`, `H9_fig4_temporal_robustness_2016_2020` (PNG 300 dpi + PDF).

---

## 5. Note de travail — Priorités (`P0` / `P1` / `P2`)

- **P0 :** Étendre H9.2–H9.4 aux schémas `R2 (SIMTOP)`, `R3 (Schaake96)` et `R4 (BATS)` dès achèvement des chaînes H8.3 (`2016–2020`), afin de vérifier si la supériorité de `Schaake96`/`SIMTOP` en étiage et de `SIMTOP`/`BATS` en crue tient en années sèches `2017` et `2019–2020`.
- **P1 :** Vérifier sur `2019–2020` si le déficit pluviométrique d'IMERG (−20 % à −37 % sur Bouregreg vs MSWEP/ERA5) dégrade les crues hivernales de `SIMTOP` et `Schaake96`.
- **P2 :** Enrichir H9.2 avec ESA CCI et ASCAT sur 2016–2020 en complément de SMAP (déjà validé sur les 5 ans).
