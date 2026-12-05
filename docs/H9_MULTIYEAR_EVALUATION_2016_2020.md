# H9 — Évaluation hydrologique pluriannuelle complète des 4 schémas Noah-MP et 8 routages harmonisés (2016–2020)

**Date :** 5 décembre 2026  
**Branche Git :** `hydro-ref-hymap3` *(aucune simulation nouvelle ; exploitation complète des 61 jobs H8.3–H10 `COMPLETED`, `ExitCode 0:0`)*  
**Statut :** **`TERMINÉ ET VALIDÉ`** (`Job 8479547` + post-traitement `h9_h12_final_exploitation.py`)

---

## 0. Contexte hydroclimatique `2016–2020` et précipitations (`H9.1`)

Sur le support strictement commun `IMERG ∩ MSWEP` (`0,10°`) et `IMERG ∩ MSWEP ∩ ERA5` (`0,25°`), la moyenne climatologique MSWEP `1981–2020` est de **`280,7 mm/an`** (`H9_1_precip_domain_2016_2020_common_support.csv`, **`F04_precip_interannual_2016_2020`**) :

| Année | IMERG 0,10° (mm) | MSWEP 0,10° (mm) | Écart IM−MS (%) | IMERG 0,25° | MSWEP 0,25° | ERA5 0,25° | z-score MSWEP | Centile | Classe hydroclimatique | Jours > 1 mm (IMERG) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| **2016** | `275,9` | `277,8` | `−0,7 %` | `275,0` | `276,6` | `279,8` | `−0,04` | `52,5 %` | Intermédiaire (T2) | `63` |
| **2017** | `173,4` | `179,4` | `−3,3 %` | `172,8` | `178,3` | `180,4` | `−1,47` | **`2,5 %`** | **Sèche extrême (T1)** | `45` |
| **2018** | `371,4` | `383,4` | `−3,1 %` | `369,9` | `381,8` | `398,3` | `+1,49` | **`92,5 %`** | **Humide (T3 — année explo.)** | `105` |
| **2019** | `180,6` | `211,9` | **`−14,8 %`** | `179,8` | `210,8` | `217,4` | `−1,00` | `17,5 %` | **Sèche (T1)** | `51` |
| **2020** | `188,4` | `210,3` | **`−10,4 %`** | `187,4` | `208,9` | `214,3` | `−1,02` | `12,5 %` | **Sèche (T1)** | `55` |

À l'échelle bassinale (`H9_1_precip_basins_2016_2020.csv`) :
- **Bouregreg :** IMERG décroche de **`−20 % à −37 %`** face à MSWEP/ERA5 en années sèches `2019–2020` (Sidi Jabeur `2019` : `237,8 mm` IMERG vs `379,2 mm` MSWEP et `351,5 mm` ERA5).
- **Haut-Sebou / Moyen Atlas :** ERA5 dépasse IMERG chaque année de **`+146` à `+198 mm/an`** en moyenne sur 5 ans (`Azzaba` : `558,4` vs `402,0 mm/an`, `−28,0 %` ; `Dar El Hamra` : `648,2` vs `450,7 mm/an`, `−30,5 %`), avec un écart maximal de `362 mm` en `2018` (`Ait Khabbach`). Les pluviomètres ABH étant absents après `2014`, aucun de ces trois produits n'est assimilé à une vérité exacte.

---

## 1. Volet A — Production hydrologique Noah-MP, partition `Qs/Qsb`, états actifs et bilans hydriques vrais (`2016–2020`)

Sources : `H9F_water_balance_instantaneous_stocks.csv`, `H9F_ET_components_and_QsQsb_basins_2016_2020.csv`, `H9F_states_active_vs_ghost_jan1.csv`, `H9F_LAI_and_deep_SM_intercomparison.csv`, **`F06_Qs_Qsb_partition_and_water_balance_2016_2020`**.

### 1.1. Bilan hydrique cumulé et moyen sur 5 ans (`2016–2020`, domaine NorthMor, stocks instantanés de restarts)

Précipitation cumulée 5 ans commune aux 4 schémas : **`P = 1 214,49 mm`** (`242,90 mm/an`).

| Schéma (`opt_run`) | `ET` moy. (mm/an) *(cumul 5 ans)* | `Qs` moy. (mm/an) *(cumul)* | `Qsb` moy. (mm/an) *(cumul)* | `Qtot` moy. (mm/an) *(cumul)* | Part `Qsb` moy. annuelle (%) | `Q / P` moy. (%) | `ΔS_active` cumul 5 ans (mm) | Résidu `WB` moy. (mm/an) *(cumul 5 ans)* | `% P` résidu |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`SIMGM`** (1) | `232,85` *(1 164,25)* | `6,92` *(34,58)* | `10,71` *(53,54)* | `17,63` *(88,13)* | `61,2 %` | `7,3 %` | `−16,53` *(dont ΔWA `−16,17`)* | **`−4,27`** *(**−21,35**)* | **`−1,76 %`** |
| **`SIMTOP`** (2) | `218,48` *(1 092,40)* | `9,56` *(47,82)* | **`18,02`** *(90,11)* | `27,59` *(137,93)* | **`66,5 %`** | `11,4 %` | `−13,74` | **`−0,42`** *(−2,09)* | `−0,17 %` |
| **`Schaake96`** (3) | `229,44` *(1 147,18)* | `8,70` *(43,52)* | **`6,83`** *(34,14)* | **`15,53`** *(77,66)* | `43,8 %` | `6,4 %` | `−8,27` | **`−0,42`** *(−2,09)* | `−0,17 %` |
| **`BATS`** (4) | **`213,35`** *(1 066,74)* | **`19,35`** *(96,74)* | `11,04` *(55,19)* | **`30,39`** *(151,93)* | **`36,5 %`** | **`12,5 %`** | `−2,21` | **`−0,39`** *(−1,96)* | `−0,16 %` |

**Contraste annuel majeur (`2016–2020`, `H9F_water_balance_instantaneous_stocks.csv`) :**
- En années sèches post-humides (`2017` après `2016`, `2019` après `2018`), **`ET/P > 1`** pour **les 4 schémas** par déstockage profond (`2017` : `1,14–1,26`, `ΔS = −53,8` à `−58,8 mm` ; `2019` : `1,07–1,16`, `ΔS = −31,9` à `−39,4 mm`).
- **Part de drainage `Qsb/(Qs+Qsb)` (domaine) :**
  - `SIMTOP` : **`59,2 %`** (`2018`) à **`72,7 %`** (`2017`) ; `75,4 %–87,4 %` en été `JJAS`. En années sèches (`2017/2019/2020`), son `Qsb` (`12,7–19,8 mm/an`) reste **nettement supérieur** à celui de `BATS` (`5,3–14,4 mm/an`) et de `Schaake96` (`3,3–7,8 mm/an`) !
  - `BATS` : dominé par le ruissellement de surface **`Qs`** (`19,35 mm/an`, soit **`2,8×` `SIMGM`** et **`2,0×` `SIMTOP`**) ; part `Qsb` annuelle la plus basse (`28,2 %–48,9 %`), chutant à `56,1 %–73,1 %` en `JJAS`.
  - `Schaake96` : génère **le plus faible `Qsb` (`6,83 mm/an`, `3,29 mm` en `2020`)** en raison du verrou `SLOPETYP=1 → SLOPE=0,10` (`GENPARM.TBL:L4`), malgré la colonne de sol la plus humide avec `SIMGM`.
- **Composantes de l'ET (`H9F_ET_components_and_QsQsb_basins_2016_2020.csv`) :** la fraction transpirée `T/ET` est quasi invariante entre schémas (`26–39 %` annuel sur le domaine, `34–56 %` à Lalla Chafia, `62–75 %` en été `JJAS` à LC). La réduction d'ET totale sous `BATS` (`−19,5 mm/an` vs `SIMGM`) se répartit à la fois sur `ESoil` (`−10` à `−18 mm/an`) et sur `TVeg` (`−5` à `−9 mm/an`), conséquence directe de l'export rapide d'eau par `Qs` (`+12,4 mm/an`).

### 1.2. États du sol, `LAI`, états fantômes et couplage vertical `r(SM1, SM4)`

- **Audit `TWS_tavg` (`H9F_TWS_content_check.csv`) :** `max|TWS_tavg − GWS_tavg − (soil + SWE + canopy)| ≤ 0,015 mm` pour les 4 schémas. Les états fantômes `WA`/`WT = 4 900,0 mm` (`R2–R4`) et `ZWT = 2,50 m` (`R3–R4`) sont strictement figés du `2016-01-01` au `2021-01-01` (`H9F_states_active_vs_ghost_jan1.csv`) et **exclus** de tout calcul de bilan et d'anomalie GRACE.
- **Écart de stock profond `SMC_L4` (`1–2 m`) :** au `2021-01-01`, `SIMGM` (`0,2239 m³/m³`) et `Schaake96` (`0,2171`) sont `+0,011` à `+0,027 m³/m³` plus humides que `BATS` (`0,2060`) et `SIMTOP` (`0,1966`). Sur la séquence `2016–2020`, `SIMGM` perd `-16,17 mm` de nappe `WA` (`4 787,8 → 4 771,7 mm`, `ZWT : 3,061 → 3,142 m`).
- **Intercomparaison `LAI` (couverture satellitaire externe incomplète) :** les 4 schémas suivent la même dynamique phénologique (`LAI_mean` domaine `0,36–0,40` en `2016/2020` vs `0,65–0,70` en `2018` ; `SIMGM > Schaake96 > SIMTOP > BATS`, écart `≤ 0,05 m²/m²` cohérent avec l'eau disponible dans le sol). *Note transparence : `MODIS_MCD15A2H` est vide (`0` fichier) et `Copernicus LAI 300 m` ne couvre pas `2019–2020` (`0` fichier `2019`, `3` en `2020` ; les archives brutes globales `2016–2018` de `2,01 Go`/décade n'ont pas produit de décade valide après filtrage/découpage).*
- **Couplage vertical `r(SM1, SM4)` (crucial pour l'EnKF SMAP) :** très faible en année humide `2018` sous `BATS` (`0,020`) et `SIMTOP` (`0,024`) contre `Schaake96` (`0,163`) et `SIMGM` (`0,261`), mais fort en année sèche `2017` (`0,519–0,706`).

### 1.3. Origine exacte du résidu de bilan hydrique plus élevé sous `SIMGM` (**100 % prouvée en Fortran & IEEE-754**)

Pourquoi `SIMGM` présente-t-il un résidu systématiquement négatif de **`−1,88 mm` (`2016`) à `−5,86 mm` (`2020`, `−3,05 %` de `P`, cumul `−21,35 mm`)**, alors que `SIMTOP`, `Schaake96` et `BATS` ferment à **`−0,38` à `−0,43 mm/an`** (`−0,11 %` à `−0,23 %` de `P`) ?

- **Mécanisme prouvé (`module_sf_noahmplsm_401.F90:L8361` & `L8459`) :** dans `GROUNDWATER`, `WA` est déclaré en **simple précision `REAL` (`float32`)** et mis à jour tous les `DT = 900 s` (`35 040` pas/an) par `WA = WA + (QIN - QDIS) * DT`.
- À **`WA ≈ 4 800 mm`**, l'unité de dernière place IEEE-754 `float32` vaut **`ULP = 2⁻¹¹ = 0,000488 mm`** (demi-ULP = **`0,000244 mm/pas`**). Sur les mailles semi-arides où `|QIN − QDIS|` correspond à `0,1–8 mm/an` (`< 0,00023 mm/pas`), l'opération **`float32(4800 − dq)` s'arrondit exactement à `4800`** (débit nul prélevé sur `WA`), tandis que `RUNSUB = QDIS` **continue d'exporter le flux exact dans `Qsb_tavg`** !
- **Preuves concordantes :** (1) le signe est systématiquement négatif (`P − ET − Qs − Qsb − ΔS < 0`, création apparente d'eau) ; (2) il **culmine l'année la plus sèche `2020`** (`−5,86 mm`, quand `Qsb = 6,65 mm/an → 0,000188 mm/pas < demi-ULP`) vs `−1,88 mm` en `2016` ; (3) il est déjà présent sur le segment **annuel** `SPINUP_OPL 2015` (`−2,65 mm`), excluant tout effet des restarts mensuels ; (4) sous `R2–R4` (`WA` inactif, stock sol `10–250 mm`, `ULP ≈ 10⁻⁵ mm`), le résidu s'effondre d'un facteur `×10` (`≤ 0,43 mm/an`).

---

## 2. Volet B — Évaluation multivariable indépendante (`2016–2020`, supports communs stricts)

*Précaution méthodologique : aucune référence satellitaire/réanalyse n'est interpolée vers la grille fine et aucune n'est traitée comme vérité exacte — leurs divergences propres font partie du diagnostic.* Figure : **`F05_multivariable_ET_SM_GRACE_2016_2020`**.

### 2.1. Évapotranspiration vs `GLEAM v4.3a` (`0,10°` commun, `2016–2020`) et `WaPOR v3` (`0,05°`, `2018–2020`)

**Face à `GLEAM v4.3a` (`H9F_ET_vs_GLEAM_common_support.csv`, `4 109` mailles domaine, `47` LC, `36` SJ, `55` Azzaba) — biais moyens 5 ans (`Σ biais / Σ GLEAM`, et moyenne non pondérée des `%` annuels entre parenthèses pour le domaine) :**

| Zone | Saison | `SIMGM` | `SIMTOP` | `Schaake96` | `BATS` |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **NorthMor (domaine)** | **Annuel** | `+29,6 mm` (`+14,9 %` / *+14,4 %*) | `+15,2 mm` (`+7,7 %` / *+7,1 %*) | `+26,3 mm` (`+13,3 %` / *+12,7 %*) | **`+10,6 mm` (`+5,4 %` / *+4,9 %*)** |
| **NorthMor (domaine)** | **Humide (Oct–Mai)** | `+26,6 mm` (`+18,4 %`) | `+14,8 mm` (`+10,3 %`) | `+23,6 mm` (`+16,3 %`) | **`+11,6 mm` (`+8,1 %`)** |
| **NorthMor (domaine)** | **Sèche (JJAS)** | `+3,0 mm` (`+5,6 %`) | **`+0,4 mm` (`+0,7 %`)** | `+2,7 mm` (`+5,1 %`) | `−1,0 mm` (`−1,9 %`) |
| **Lalla Chafia** | Annuel *(Hum / Sec)* | `+7,7 %` *(+9,9 / +0,5)* | `+4,4 %` *(+6,5 / −2,4)* | `+8,7 %` *(+10,6 / +2,6)* | **`+1,0 %`** *(+3,1 / −5,9)* |
| **Sidi Jabeur** | Annuel *(Hum / Sec)* | `+2,3 %` *(+0,8 / +7,9)* | `−2,7 %` *(−4,0 / +2,4)* | `+3,6 %` *(+1,9 / +9,8)* | `−3,8 %` *(−5,0 / +0,8)* |
| **Azzaba (Haut-Sebou)** | **Annuel *(Hum / Sec)*** | `+14,4 %` *(+9,6 / **+25,1**)* | `+9,6 %` *(+4,7 / **+20,6**)* | `+12,9 %` *(+7,9 / **+24,0**)* | **`+6,0 %`** *(+1,0 / **+17,0**)* |

*Note régionale vs bassinale :* sur le domaine (`r_spatial = 0,79–0,87`), le biais positif est **concentré en saison humide** (`Oct–Mai`) ; en revanche, dans le **Haut-Sebou (`Azzaba`)**, le biais positif est **dominant en saison sèche `JJAS`** (`+17,0 %` à `+25,1 %`). De plus, en `2020` (sec), Bouregreg bascule en **sous-estimation hivernale** (`−20 %` à `−27 %` annuel à LC/SJ) sous l'effet du décrochage d'IMERG.

**Face à `WaPOR v3 AETI` (`H9F_ET_vs_WaPOR_2018_2020_4schemes.csv`, `scale=1,0` lu depuis métadonnées GDAL, `5 570` mailles `0,05°`) — INVERSION UNIVERSELLE DU SIGNE ENTRE `2018` ET `2019–2020` :**

| Année (régime) | Zone | `WaPOR` (mm) | `SIMGM` | `SIMTOP` | `Schaake96` | `BATS` | `r` spatial |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **2018 (Humide)** | Domaine | `360,1` | `+33,5 %` | `+30,5 %` | `+32,9 %` | **`+21,7 %`** | `0,658–0,681` |
| **2018 (Humide)** | Lalla Chafia | `491,8` | `+23,5 %` | `+21,3 %` | `+24,6 %` | **`+13,9 %`** | `−0,40 à +0,20` |
| **2019 (Sec)** | Domaine | `360,1` | **`−13,7 %`** | **`−17,2 %`** | **`−14,6 %`** | **`−20,9 %`** | `0,644–0,659` |
| **2019 (Sec)** | Lalla Chafia | `480,4` | **`−31,4 %`** | **`−33,2 %`** | **`−30,6 %`** | **`−35,5 %`** | `0,255–0,451` |
| **2020 (Sec)** | Domaine | `349,5` | **`−13,8 %`** | **`−17,4 %`** | **`−15,9 %`** | **`−19,9 %`** | `0,606–0,622` |
| **2020 (Sec)** | Lalla Chafia | `441,9` | **`−36,7 %`** | **`−38,8 %`** | **`−36,6 %`** | **`−40,2 %`** | `0,478–0,556` |

L'inversion `+22/+34 %` (`2018`) → `−14/−21 %` (`2019–2020`) sur le domaine (`−31 %` à `−40 %` à Lalla Chafia ; `−5 %` à `−13 %` à Azzaba) affecte **identiquement les 4 schémas** : elle reflète le couplage entre le déficit pluviométrique d'IMERG en années sèches et l'irrigation / enracinement profond détectés par WaPOR mais absents du modèle (`crop=0`).

### 2.2. Humidité du sol de surface `SM1` vs `SMAP`, `ESA CCI` et `ASCAT` (`2016–2020`, régional vs bassin vs pixel)

Sources : `H9F_SM1_vs_SMAP_union_AMPM_D8.csv` et `H9F_SM1_vs_ESACCI_ASCAT_2016_2020_4schemes.csv`.

| Produit (résolution) | Zone | `n_pix` / `n_jours` | `r` bassin (`min–max` 4 sch.) | `r` médian pixel (`min–max`) | Biais bassin (`m³/m³`) | `ubRMSE` bassin (`m³/m³`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`SMAP SPL3SMP_E`** (9 km D8, AM/PM) | **Domaine** | `5 214` / `922` | `0,728–0,734` | **`0,426–0,446`** | `+0,0355 à +0,0398` | `0,0291–0,0314` |
| **`SMAP SPL3SMP_E`** (9 km D8) | **Lalla Chafia** | `42` / `1 081` | **`0,880–0,882`** | **`0,861–0,865`** | `+0,0057 à +0,0079` | `0,0414–0,0418` |
| **`SMAP SPL3SMP_E`** (9 km D8) | **Sidi Jabeur** | `37` / `1 055` | **`0,829–0,831`** | **`0,807–0,809`** | `+0,0162 à +0,0185` | `0,0371–0,0373` |
| **`SMAP SPL3SMP_E`** (9 km D8) | **Azzaba** | `48` / `970` | `0,668–0,679` | `0,644–0,652` | `+0,0326 à +0,0356` | `0,0397–0,0413` |
| **`ESA CCI v08.1`** (0,25°, combiné) | **Domaine** | `672` / `1 384` | **`0,947`** *(identique)* | `0,814–0,817` | **`−0,0220 à −0,0252`** | `0,0163–0,0177` |
| **`ESA CCI v08.1`** (0,25°) | **Lalla Chafia** | `13` / `1 661` | `0,948–0,951` | `0,930–0,932` | `−0,0179 à −0,0199` | `0,0192–0,0197` |
| **`ESA CCI v08.1`** (0,25°) | **Sidi Jabeur** | `12` / `1 607` | `0,943–0,945` | `0,923–0,924` | `−0,0163 à −0,0184` | `0,0200–0,0202` |
| **`ESA CCI v08.1`** (0,25°) | **Azzaba** | `14` / `1 158` | `0,904–0,905` | `0,842–0,845` | `−0,0348 à −0,0372` | `0,0223–0,0230` |
| **`ASCAT SWI_005`** (0,10°, 1 j / 3) | **Domaine** | `4 072` / `609` | `0,488–0,491` | **`−0,111 à −0,099`** | `NA` *(indice %)* | `NA` |
| **`ASCAT SWI_005`** (0,10°, 1 j / 3) | **Lalla Chafia** | `47` / `609` | **`0,849–0,850`** | `0,827–0,829` | `NA` | `NA` |
| **`ASCAT SWI_005`** (0,10°, 1 j / 3) | **Sidi Jabeur** | `36` / `609` | `0,796–0,797` | `0,765–0,768` | `NA` | `NA` |
| **`ASCAT SWI_005`** (0,10°, 1 j / 3) | **Azzaba** | `55` / `609` | **`0,107–0,117`** | `0,041–0,049` | `NA` | `NA` |

**Trois enseignements clés :**
1. **Invariance quasi totale de `SM1` entre les 4 schémas** (`Δr ≤ 0,011` sur tous produits/zones).
2. **Divergences intrinsèques des produits satellitaires :** `SMAP` donne un biais modèle positif (`+0,006 à +0,040`), tandis qu'`ESA CCI` donne un biais négatif (`−0,016 à −0,037`) et des corrélations très élevées (mise à l'échelle historique ESA CCI sur GLDAS-Noah). `ASCAT` concorde bien sur le Bouregreg (`r = 0,80–0,85`) mais échoue sur le relief complexe d'`Azzaba` (`r = 0,11`) et les pixels arides sahariens (`r_pixel_median = −0,10`, diffusion de volume bande C).
3. **Écart régional vs pixel :** sur le domaine, la moyenne spatiale lisse le bruit (`r_bassin = 0,73` SMAP vs `r_pixel = 0,43`), tandis que sur les bassins du Bouregreg les deux échelles convergent (`0,88` vs `0,86` LC).

### 2.3. Anomalies de stock total d'eau vs `GRACE / GRACE-FO` (`43 / 60` mois, `159` mailles `0,5°`)

Lacune `2017–2018` strictement préservée sans interpolation (`H9F_TWSA_vs_GRACE_common_months.csv`) :

| Schéma | Définition TWS actif | `r` TWSA | `RMSE` (mm) | `std_sim / std_GRACE` |
| :--- | :--- | :---: | :---: | :---: |
| **`SIMGM`** | `sol(0–2 m) + SWE + canopée + WA(actif)` | **`0,687`** | **`20,30`** | **`0,976`** |
| **`SIMTOP`** | `sol(0–2 m) + SWE + canopée` *(WA fantôme exclu)* | `0,670` | `20,48` | `0,935` |
| **`Schaake96`** | `sol(0–2 m) + SWE + canopée` *(WA fantôme exclu)* | `0,640` | `21,29` | `0,925` |
| **`BATS`** | `sol(0–2 m) + SWE + canopée` *(WA fantôme exclu)* | `0,601` | `21,71` | `0,844` |

Le réservoir actif `WA` de `SIMGM` améliore légèrement la corrélation et l'amplitude régionales face à GRACE, tandis que l'export rapide de ruissellement de `BATS` amortit l'amplitude de variation de stock (`0,844`).

---

## 3. Volet C — Hydrométrie sur les 8 routages harmonisés (`2016–2020`, `coldstart 2015-01-01`)

*Séparation stricte : **Bouregreg = journalier** (`Lalla Chafia` 1 826 j, `Sidi Jabeur` 1 827 j) ; **Haut-Sebou & Ksob = mensuel** (aucune conversion mensuel → journalier).* Figures : **`F07`**, **`F08`**, **`F09`**, **`F10`**, **`FS04`**.

### 3.1. Performances journalières — Bouregreg (`Lalla Chafia` & `Sidi Jabeur`, `H9H_hydrometry_metrics_10stations.csv`)

| Routeur | Schéma | Station | `2016–2020` KGE / PBIAS | `2016` (Int.) | `2017` (Sec) | `2018` (Hum.) | `2019` (Sec) | `2020` (Sec) | **Hors `2018`** | **Secs `17/19/20`** |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`H2-L0`** | `SIMGM` | **LC** | `+0,155` / `+4,3 %`* | `+0,090` / `−3,0 %` | `−0,007` / `−17,0 %` | `+0,079` / `−17,9 %` | `−0,438` / **`+126,8 %`** | `−0,604` / **`+136,3 %`** | `−0,012` / `+32,2 %` | `−0,113` / `+51,3 %` |
| **`H2-L0`** | `SIMTOP` | **LC** | `+0,454` / `+35,0 %` | `+0,274` / `+22,5 %` | **`+0,193`** / `+51,0 %` | **`+0,589`** / `+13,2 %` | `−0,087` / **`+94,6 %`** | `−0,786` / **`+166,5 %`** | `+0,111` / `+62,2 %` | `−0,033` / **`+83,8 %`** |
| **`H2-L0`** | `Schaake96` | **LC** | **`+0,515`** / **`−15,8 %`** | `+0,148` / `−37,4 %` | `+0,129` / `−19,2 %` | `+0,574` / **`−8,6 %`** | **`+0,317`** / `−26,3 %` | **`+0,403`** / **`+0,6 %`** | `+0,175` / **`−24,7 %`** | **`+0,181`** / **`−17,8 %`** |
| **`H2-L0`** | `BATS` | **LC** | `+0,201` / `+66,2 %` | **`+0,443`** / `+36,8 %` | `+0,078` / `+85,0 %` | `+0,176` / `+62,5 %` | `+0,097` / `+68,2 %` | `−0,463` / `+136,2 %` | **`+0,195`** / `+70,7 %` | `+0,035` / `+89,1 %` |
| **`H2-L0`** | `SIMGM` | **SJ** | `−0,051` / `−42,8 %` | `+0,047` / `−11,0 %` | `+0,016` / `−30,0 %` | `−0,161` / `−63,8 %` | `−0,032` / `+5,5 %` | `−0,062` / `−38,7 %` | `−0,005` / `−19,8 %` | `−0,018` / `−22,5 %` |
| **`H2-L0`** | `SIMTOP` | **SJ** | `+0,235` / **`−3,5 %`** | `+0,127` / `+45,3 %` | `+0,227` / `+43,9 %` | `+0,168` / `−29,6 %` | `−0,026` / `+14,5 %` | `+0,116` / **`−2,7 %`** | `+0,147` / `+25,2 %` | `+0,145` / `+19,0 %` |
| **`H2-L0`** | `Schaake96` | **SJ** | `+0,055` / `−53,1 %` | `+0,032` / `−41,9 %` | `+0,159` / `−33,0 %` | `+0,077` / `−53,7 %` | `−0,241` / `−64,1 %` | `−0,240` / `−71,9 %` | `−0,077` / `−52,5 %` | `−0,107` / `−55,7 %` |
| **`H2-L0`** | `BATS` | **SJ** | **`+0,476`** / **`+0,7 %`** | **`+0,347`** / `+39,6 %` | **`+0,321`** / `+56,3 %` | **`+0,466`** / **`−11,8 %`** | **`+0,110`** / `−14,1 %` | **`+0,199`** / `−26,6 %` | **`+0,370`** / **`+14,5 %`** | **`+0,357`** / **`+6,7 %`** |
| **`H3-FP1`** | `SIMGM` | LC / SJ | `−0,048` / `−0,312` | — | — | `−0,243` / `−0,549` | — | — | `−0,232` / `−0,299` | `−0,311` / `−0,305` |
| **`H3-FP1`** | `SIMTOP` | LC / SJ | `+0,202` / `−0,110` | — | — | `+0,225` / `−0,251` | — | — | `−0,109` / `−0,184` | `−0,227` / `−0,177` |
| **`H3-FP1`** | `Schaake96` | LC / SJ | `+0,274` / `−0,172` | — | — | `+0,276` / `−0,215` | — | — | `−0,039` / `−0,261` | `−0,029` / `−0,287` |
| **`H3-FP1`** | `BATS` | LC / SJ | **`+0,212`** / **`+0,042`** | — | — | `+0,233` / `−0,045` | — | — | `+0,001` / `−0,058` | `−0,115` / `−0,066` |

*\*Compensation d'erreurs : le `PBIAS = +4,3 %` de `SIMGM` à LC masque `−17,9 %` (`2018`) et `+126,8 % / +136,3 %` (`2019 / 2020`). Note aussi la **compensation production × routage** pour `BATS` à LC : son `KGE` passe de `+0,201` (`H2-L0`) à `+0,212` (`H3-FP1`) parce que le laminage en plaine amortit sa sur-pointe (`α : 1,335 → 0,943`), alors que sa corrélation chute (`r : 0,703 → 0,580`) !*

### 3.2. Performances mensuelles — Haut-Sebou et Ksob (`8` stations mensuelles, `H2-L0` `2016–2020`)

| Station (`N` mois, statut) | `Qobs` (m³/s) | `SIMGM` KGE / PBIAS | `SIMTOP` KGE / PBIAS | `Schaake96` KGE / PBIAS | `BATS` KGE / PBIAS |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Azzaba** (`60`, cœur) | `9,53` | `−0,264` / `−77,5 %` | `+0,051` / `−60,6 %` | `−0,150` / `−79,3 %` | **`+0,290`** / **`−45,1 %`** |
| **Ain Timedrine** (`60`, cœur) | `9,17` | `−0,332` / `−77,3 %` | `+0,070` / `−60,2 %` | `−0,148` / `−79,7 %` | **`+0,295`** / **`−45,5 %`** |
| **Pont de Mdez** (`44`, cœur*) | `3,97` | `−0,218` / `−58,0 %` | `+0,301` / `−22,1 %` | `−0,002` / `−61,9 %` | **`+0,448`** / **`+5,0 %`** |
| **Dar El Hamra** (`60`, cœur) | `1,93` | `−0,265` / `−78,1 %` | `−0,043` / `−65,6 %` | `−0,223` / `−83,7 %` | **`+0,132`** / **`−53,5 %`** |
| *Moyenne 4 st. cœur Sebou* | — | *`−0,270` / `−72,7 %`* | *`+0,095` / `−52,1 %`* | *`−0,131` / `−76,1 %`* | ***`+0,291` / `−34,8 %`*** |
| **Pont Ait Aissa** (`60`, 253 km²) | `0,38` | `−0,367` / `−74,1 %` | `+0,164` / `−43,3 %` | `−0,252` / `−80,8 %` | **`+0,180`** / **`−38,1 %`** |
| **Ait Khabbach** (`44`, Guigou*) | `0,27` | `−0,216` / `+72,8 %` | `−1,704` / `+250,8 %` | `−0,376` / `+107,2 %` | `−3,807` / `+432,3 %` |
| **El Mers** (`20`, sec. `16–17`) | `1,70` | `−0,109` / `−55,7 %` | `+0,464` / `−30,5 %` | `−0,053` / `−73,8 %` | **`+0,789`** / **`−13,5 %`** |
| **Adamna** (`20`, Ksob `16–17`) | `0,65` | `−0,037` / `+86,9 %` | `−1,314` / `+198,9 %` | **`+0,225`** / **`+33,8 %`** | `−1,657` / `+187,3 %` |

*\*Données `2020` absentes (`NA` véritable, non compté comme échec). Sous `H3-FP1`, les débits mensuels du Haut-Sebou sont quasi identiques (`ΔPBIAS < 0,2 %`, `ΔKGE ≤ 0,03`).*

### 3.3. Hautes eaux (`P75/P90/P95`) et crues majeures isolées (`2016–2020`)

Seuils observés fixes `2016–2020` (`H9H_flood_thresholds_daily.csv`) :
- **Lalla Chafia `P95` (`≥ 15,85 m³/s`, `92 j`) sous `H2-L0` :** **`BATS` `KGE = +0,445` (`+6,0 %`)** > `SIMTOP` `+0,330` (`−38,9 %`) > `Schaake96` `+0,260` (`−45,0 %`) > `SIMGM` `−0,279` (`−72,4 %`).
- **Sidi Jabeur `P95` (`≥ 20,67 m³/s`, `92 j`) sous `H2-L0` :** **`BATS` `KGE = +0,190` (`−51,4 %`)** > `SIMTOP` `−0,122` (`−70,6 %`) > `Schaake96` `−0,133` (`−74,3 %`) > `SIMGM` `−0,379` (`−87,5 %`).
- **Sous `H3-FP1` :** chute généralisée des `P95` (`SIMTOP` `−0,197` / `−59,5 %` LC et `−0,553` / `−87,2 %` SJ ; `BATS` `+0,279` / `−26,8 %` LC et `−0,406` / `−80,2 %` SJ).
**20 crues majeures isolées `2016–2020`** (`10` à Lalla Chafia : `2` en 2016, `1` en 2017, `6` en 2018, `1` en 2020 ; `10` à Sidi Jabeur : `1` en 2016, `1` en 2017, `6` en 2018, `2` en 2020 ; fenêtre `[−5 j, +10 j]`, `H9H_flood_events_2016_2020_daily.csv`) :

| Routeur | Schéma | Ratio pic médian (`LC` / `SJ`) | Méd. `|Err. pic|` (%) | Méd. `Err. vol.` (%) | Décalage médian (j) | Pics en bord gauche / droit (`/20`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`H2-L0`** | **`BATS`** | **`0,578`** (**`0,802`** / **`0,378`**) | **`47,6 %`** | **`−16,8 %`** *(+17,5 / −33,6)* | **`0,0 j`** | `1 / 1` |
| **`H2-L0`** | `SIMTOP` | `0,272` (`0,470` / `0,202`) | `72,8 %` | `−35,1 %` | `0,0 j` | `0 / 1` |
| **`H2-L0`** | `Schaake96` | `0,229` (`0,403` / `0,148`) | `78,9 %` | `−69,7 %` | `−0,5 j` | `0 / 0` |
| **`H2-L0`** | `SIMGM` | `0,117` (`0,221` / `0,078`) | `88,3 %` | `−74,5 %` | `0,0 j` | `1 / 1` |
| **`H3-FP1`** | `BATS` | `0,174` | `82,7 %` | `−37,9 %` | **`+4,0 j`** | `2 / 4` |
| **`H3-FP1`** | `SIMTOP` | `0,104` | `89,6 %` | `−51,3 %` | **`+9,5 j`** | `2 / 10` |
| **`H3-FP1`** | `Schaake96` | `0,073` | `92,8 %` | `−76,2 %` | **`+3,5 j`** | `3 / 3` |
| **`H3-FP1`** | `SIMGM` | `0,055` | `94,5 %` | `−83,6 %` | **`+8,0 j`** | `3 / 9` |

Sous `HyMAP-2 L0`, le phasage temporel est quasi exact (`0,0 j` médian) et **`BATS` capture le mieux les pics et volumes de crue** (`ratio = 0,802` à LC). Sous `HyMAP-3 FP1`, les pics sont écrêtés de `83 %` à `95 %` et retardés de `+3,5` à `+9,5 j` (jusqu'à `10/20` pics rejetés au bord droit `+10 j` de la fenêtre pour `SIMTOP` !).

### 3.4. Étiages (`JJAS`, `JJA`, `Q95`, assecs) et courbes de débits classés (`FDC`)

Sources : `H9H_lowflows_daily.csv` et `H9H_fdc_daily.csv` (`HyMAP-2 L0`, `2016–2020`) :

| Schéma | Station | `MAE` JJAS 5 ans (m³/s) | `MAE` JJA 5 ans | `MAE` JJAS sec `17/19/20` | `Q95exc` sim vs obs (m³/s) | Jours `Q ≤ 0,10` sim / obs | Jours `Q ≤ 0,50` sim / obs | `Q50` FDC sim / obs |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`SIMGM`** | LC / SJ | `2,683` / `2,055` | `2,662` / `1,785` | `1,845` / `1,873` | `1,385` (`0,017`) / `1,121` (`0,0`) | `0 / 420` ; `0 / 617` | `0 / 865` ; `0 / 969` | `2,33` (`0,60`) / `1,83` (`0,41`) |
| **`SIMTOP`** | LC / SJ | `1,515` / `2,085` | `1,487` / `1,840` | `1,285` / `1,911` | `0,957` (`0,017`) / `1,137` (`0,0`) | `0 / 420` ; `0 / 617` | `0 / 865` ; `0 / 969` | `2,28` (`0,60`) / `2,42` (`0,41`) |
| **`Schaake96`** | LC / SJ | **`0,744` / `1,097`** | **`0,614` / `0,732`** | **`0,531` / `0,996`** | **`0,172`** / **`0,181`** | `0 / 420` ; `0 / 617` | **`635 / 865` ; `597 / 969`** | **`0,72`** / **`0,72`** |
| **`BATS`** | LC / SJ | `1,472` / `1,728` | `1,385` / `1,431` | `1,111` / `1,471` | `0,556` / `0,558` | `0 / 420` ; `0 / 617` | `64 / 865` ; `48 / 969` | `1,78` / `1,80` |

- **`Schaake96` surclasse nettement tous les autres schémas sur les basses eaux** (`MAE JJAS` moyenne `0,920 m³/s` vs `1,600` `BATS`, `1,800` `SIMTOP`, `2,369` `SIMGM` ; seul schéma descendant régulièrement sous `0,50 m³/s`).
- **Aucun schéma ne reproduit les assecs stricts (`Q ≤ 0,10 m³/s`)** : `0 jour` simulé contre `420 j` (durée max `84 j`) à LC et `617 j` (durée max `110 j`) à SJ.

### 3.5. Récessions appariées (`2016–2020`, `60` segments LC, `51` segments SJ)

Source : `H9H_recessions_paired_daily.csv`. **Résultat majeur sur 5 ans :**

| Routeur | Schéma | LC reproduits (`%`, statut) | LC `n` non-monot. | LC `τ_sim / τ_obs` (`ratio`) | SJ reproduits (`%`, statut) | SJ `n` non-monot. | SJ `τ_sim / τ_obs` (`ratio`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`H2-L0`** | `SIMGM` | `24/60` (`40,0 %`, `non_reproduit`) | `5` | `7,41 / 5,82 j` (`1,96`) | `34/51` (`66,7 %`, `reproduit`) | `1` | `13,40 / 3,46 j` (`4,85`) |
| **`H2-L0`** | `SIMTOP` | `34/60` (`56,7 %`, `reproduit`) | `3` | `16,13 / 6,41 j` (`2,17`) | **`41/51` (`80,4 %`, `reproduit`)** | `0` | `17,33 / 4,11 j` (`4,83`) |
| **`H2-L0`** | `Schaake96` | **`42/60` (`70,0 %`, `reproduit`)** | `3` | **`6,54 / 6,35 j` (`1,08`)** | `37/51` (`72,5 %`, `reproduit`) | `4` | `10,50 / 4,30 j` (`2,59`) |
| **`H2-L0`** | `BATS` | `30/60` (`50,0 %`, `reproduit`) | `4` | `4,22 / 6,03 j` (**`0,98`**) | `39/51` (`76,5 %`, `reproduit`) | `1` | **`7,28 / 3,72 j` (`2,20`)** |
| **`H3-FP1`** | `SIMGM` | `19/60` (`31,7 %`, **`non_reproduit`**) | **`31`** | `48,68 / 15,41 j` (`3,49`) | `12/51` (`23,5 %`, **`non_reproduit`**) | **`28`** | `40,23 / 10,16 j` (`5,67`) |
| **`H3-FP1`** | `SIMTOP` | `25/60` (`41,7 %`, **`non_reproduit`**) | `24` | `34,58 / 12,18 j` (`2,24`) | `19/51` (`37,3 %`, **`non_reproduit`**) | **`27`** | **`106,97 / 6,38 j` (`20,74`)** |
| **`H3-FP1`** | `Schaake96` | `28/60` (`46,7 %`, **`non_reproduit`**) | `12` | `15,02 / 6,92 j` (`1,71`) | `25/51` (`49,0 %`, **`non_reproduit`**) | `12` | `27,43 / 3,72 j` (`5,09`) |
| **`H3-FP1`** | `BATS` | `26/60` (`43,3 %`, **`non_reproduit`**) | `22` | `17,95 / 13,18 j` (`1,36`) | `23/51` (`45,1 %`, **`non_reproduit`**) | `16` | `50,68 / 6,05 j` (`8,49`) |

Sous **`HyMAP-3 FP1`** (LDT global original), **8 couples `(schéma, station)` sur 8 échouent** sous le seuil de `50 %` de reproductibilité (12 à 31 segments non monotones où l'onde retardée monte encore pendant que l'oued réel décrue, et `τ_sim` jusqu'à `107 j` pour `SIMTOP` à SJ). Sous **`HyMAP-2 L0`**, **`Schaake96` (`71,2 %`, `τ_ratio = 1,08` à LC)** et **`BATS` (`63,2 %`, `|log10 τ| = 0,176`, meilleur temps de tarissement moyen)** dominent.
