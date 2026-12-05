# H11 — Réévaluation des analyses de sensibilité restantes, priorisation (`P0`/`P1`/`P2`) et qualification HyMAP-3 Faster

**Date :** 5 décembre 2026 *(révisé intégralement à la lumière des résultats pluriannuels 4 schémas 2016–2020)*  
**Branche Git :** `hydro-ref-hymap3` *(aucune nouvelle simulation, aucune modification du code Fortran, aucune calibration, aucune installation de Faster)*

---

## 1. Synthèse décisionnelle : quelles sensibilités restent réellement utiles après `2016–2020` ?

L'exploitation complète des simulations pluriannuelles des quatre schémas (`2016–2020` × 2 routeurs harmonisés) a levé la quasi-totalité des ambiguïtés liées à l'année humide `2018`. En conséquence, la liste des sensibilités résiduelles est désormais **strictement hiérarchisée** selon quatre critères explicites : (1) hypothèse physique testée, (2) protocole minimal sans calibration aveugle, (3) coût HPC réel sur Toubkal, et (4) conclusion scientifique susceptible d'être modifiée.

| Priorité | Sensibilité | Hypothèse physique testée | Protocole minimal | Coût HPC estimé | Conclusion susceptible d'être modifiée |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **`P0`** | **1. Forçage précipitations (`IMERG` vs `MSWEP` / `ERA5`)** | Le déficit permanent du Haut-Sebou (`-35 %` à `-76 %` sur les 4 schémas) et le biais sec Bouregreg en `2019–2020` proviennent pour `30–50 %` du sous-forçage pluviométrique d'IMERG en relief montagneux et en années sèches | Désagrégation horaire `ERA5 hourly tp` (et/ou `MSWEP v2.8 3h`) sur **`SIMTOP` + `Schaake96`** (`2017–2020`, `HyMAP-2 L0`), même grille/tables | ~`20 h` mur × 32 cœurs (`~640 CPU-h`, 2 schémas × 4 ans) + `20 min` routage | Part exacte forçage vs karst dans le Haut-Sebou ; éventuelle amélioration de `Schaake96` sur Sidi Jabeur et réduction du biais ET négatif vs WaPOR en `2019–2020` |
| **`P0`** | **2. Paramètres hydrauliques semi-arides HyMAP-3 (`rivhgt`, `rivman`, `rivwth`)** | La faillite des récessions (`< 50 %` sur les 4 schémas en `2016–2020`) et la chute de KGE sous `HyMAP-3 FP1` sont causées par le plancher global `rivhgt = 0,50 m`, le plafond `rivman = 0,10416` et le rétrécissement `rivwth_merged` | Régénération physiquement fondée du LDT HyMAP-3 en contexte semi-aride (sans calibration par station) + validation croisée sur **Sentinel-1 / JRC GSW** des surfaces inondées + test sur 2015–2020 (`4 schémas`) | ~`1 h` mur × 16 cœurs (`~16 CPU-h` pour 4 routages 6 ans) | Capacité de `HyMAP-3 FP1` à devenir la référence hydrométrique principale à la place de `HyMAP-2 linres=0` |
| **`P1`** | **3. Paramètre `SLOPE` de `Schaake96` (`0,10 → 0,35` via `GENPARM.TBL`)** | Le verrou `SLOPETYP=1 → SLOPE=0,10` codé en dur explique à lui seul la sous-estimation massive de `Schaake96` à Sidi Jabeur (`-53,1 %`) et sur le Haut-Sebou (`-76,1 %`), tout en préservant son avantage en étiage JJAS (`0,92 m³/s`) | Copie isolée `GENPARM_slope035.TBL` (ligne 4 : `0.1 → 0.35`, **zéro recompilation**) sur `R3_SCHAAKE96` (`2016–2020` après `2–3 ans` de rééquilibrage `2013–2015`) + routage `HyMAP-2 L0` | ~`18 h` mur × 32 cœurs (`~576 CPU-h`, 8 ans) + `15 min` routage | Possible émergence d'un schéma unique combinant les étiages de `Schaake96` et un bilan volumique proche de `SIMTOP` (vérifier si `SLOPE=0,35` ne détruit pas les étiages JJAS) |
| **`P1`** | **4. Paramètres de drainage `SIMTOP` (`f_zwt` / `Qsb_max`) et d'infiltration/pédologie** | La surestimation de `SIMTOP` en années sèches à Lalla Chafia (`+83,8 %` en `2017/2019/2020`, `+166,5 %` en `2020`) et son plancher estival (`Q95 = 0,96–1,14 m³/s`) découlent du taux de drainage exponentiel `ZWTEQ` par défaut | Test de sensibilité borné sur les paramètres `MPTABLE`/`SOILPARM` (conductivité saturée `DKSAT`, exposant `BEXP`, sans calibration aveugle) sur `2017–2020` (`SIMTOP` et `BATS`) | ~`10 h` mur × 32 cœurs (`~320 CPU-h`) par variante | Réduction du biais sec de `SIMTOP` à Lalla Chafia sans dégrader Sidi Jabeur ni le Haut-Sebou |
| **`P2`** | **5. Sensibilité aux conditions initiales (`CI sèche` vs `CI humide`)** | Vérifier formellement l'oubli complet des conditions initiales au bout de `11 ans` (`2005–2015`), en distinguant stabilité interannuelle et convergence prouvée | Deux mini-spin-ups jumeaux `2005–2015` sur `SIMTOP` (`SMC_init = 0,10` vs `0,35`) et diagnostic `|ΔSMC_L4(t)|`, `|ΔQsb(t)|` | ~`51 h` mur × 32 cœurs (`~1 632 CPU-h`) | Transformation de « stabilité interannuelle vérifiée » en « convergence formellement démontrée » (peu susceptible de changer le classement des 4 schémas) |
| **`P2`** | **6. Qualification de `HyMAP-3 Faster`** | Accélération HPC du routage pour les futurs ensembles d'assimilation SMAP (20–50 membres sur 5 ans) sans altérer la physique | Protocole de non-régression + benchmark `16/32/64` cœurs détaillé en §4 (uniquement lorsque le code Faster sera disponible) | ~`2 h` mur (tests 2017–2018) | Faisabilité opérationnelle du couplage EnKF-SMAP + HyMAP-3 à grande échelle (aucun impact sur les conclusions hydrologiques Open-Loop) |

---

## 2. Analyse approfondie des sensibilités `P0` et `P1` à la lumière des 4 schémas (`2016–2020`)

### 2.1. `P0` — Sensibilité aux précipitations (`IMERG` vs `MSWEP` / `ERA5`)

L'évaluation des 4 schémas sur `2016–2020` renforce considérablement le statut **`P0`** du forçage pluviométrique :

| Bassin | `P` moy. `16–20` IMERG (mm/an) | MSWEP (mm/an) | ERA5 (mm/an) | Écart IMERG vs ERA5 | PBIAS `16–20` (`H2_L0`) : `BATS` / `SIMTOP` / `SIMGM` / `Schaake96` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Azzaba (Haut-Sebou)** | `402,0` | `345,2` | **`558,4`** | **`−28,0 %`** (`−156 mm/an`) | `−45,1 %` / `−60,6 %` / `−77,5 %` / `−79,3 %` |
| **Ain Timedrine (Sebou)** | `400,6` | `344,2` | **`557,4`** | **`−28,1 %`** (`−157 mm/an`) | `−45,5 %` / `−60,2 %` / `−77,3 %` / `−79,7 %` |
| **Pont de Mdez (Sebou)** | `388,8` | `329,7` | **`534,6`** | **`−27,3 %`** (`−146 mm/an`) | `+5,0 %` / `−22,1 %` / `−58,0 %` / `−61,9 %` |
| **Dar El Hamra (Zloul)** | `450,7` | `393,9` | **`648,2`** | **`−30,5 %`** (`−198 mm/an`) | `−53,5 %` / `−65,6 %` / `−78,1 %` / `−83,7 %` |
| **Lalla Chafia (Bouregreg)** | `425,3` | `476,6` | `486,0` | `−12,5 %` (`−61 mm/an`) | `+66,2 %` / `+35,0 %` / `+4,3 %` / `−15,8 %` |
| **Sidi Jabeur (Bouregreg)** | `372,8` | `468,9` | `453,5` | `−17,8 %` (`−81 mm/an`) | `+0,7 %` / `−3,5 %` / `−42,8 %` / `−53,1 %` |

**Enseignements nouveaux issus des 4 schémas (`2016–2020`) :**
1. **Haut-Sebou :** même le schéma le plus productif (**`BATS`**, qui surestime déjà Lalla Chafia de `+66,2 %`) conserve un déficit moyen de **`−34,8 %`** sur les 4 stations cœur du Haut-Sebou (`−45,1 %` à Azzaba, `−53,5 %` à Dar El Hamra), et **`−57 %` à `−67 %`** en été `JJAS` (`Azzaba`, `Ain Timedrine`, `Pont Ait Aissa`). Cela confirme à 100 % que le déficit du Haut-Sebou est **hors de portée du seul choix de schéma Noah-MP** et résulte conjointement du sous-forçage orographique IMERG (`−146` à `−198 mm/an` vs ERA5) et de l'hydrogéologie karstique du Moyen Atlas.
2. **Bouregreg en années sèches (`2019–2020`) :** le résultat `2016–2020` apporte un éclairage paradoxal crucial : bien qu'IMERG sous-estime MSWEP/ERA5 de `−20 % à −37 %` sur Bouregreg en `2019–2020`, `SIMTOP` (`+95 %` et `+166 %`), `BATS` (`+68 %` et `+136 %`) et `SIMGM` (`+127 %` et `+136 %`) **surestiment déjà fortement Lalla Chafia** ! Remplacer IMERG par ERA5/MSWEP augmenterait donc probablement la surproduction de `SIMTOP`/`BATS` à Lalla Chafia tout en aidant `Schaake96` sur Sidi Jabeur (`−64 %` et `−72 %` en `2019–2020`). Un test `ERA5 hourly` sur le binôme `SIMTOP` + `Schaake96` est donc scientifiquement indispensable pour démêler forçage et biais structurel.
3. **Faisabilité LISF :** dans `data/forcing/`, seuls `MERRA-2` et `GPM IMERG` sont actuellement au format sous-journalier natif LIS (`MSWEP`/`ERA5` locaux étant journaliers). Le test exige donc soit le téléchargement d'`ERA5 hourly` / `MSWEP v2.8 3h`, soit une désagrégation temporelle transparente (hors périmètre de la présente session).

### 2.2. `P1` — Sensibilité `SLOPE` de `Schaake96` (`GENPARM.TBL`, sans recompilation)

L'évaluation `2016–2020` rend cette sensibilité particulièrement attractive : **`Schaake96` obtient le meilleur KGE 5 ans à Lalla Chafia (`+0,515`), la meilleure MAE JJAS (`0,920 m³/s`), le meilleur taux de récessions (`71,2 %`, $\tau_{\text{ratio}} = 1,08$ à LC) et le seul biais réaliste en années sèches à Lalla Chafia (`−17,8 %`, `+0,6 %` en `2020`)**, mais échoue sur Sidi Jabeur (`−53,1 %`) et le Haut-Sebou (`−76,1 %`) en raison du facteur **`SLOPE = 0,10`** codé en dur via `SLOPETYP = 1` (`module_sf_noahmpdrv_401.F90:L703`, lu dynamiquement à la ligne 4 de `data/land_params/noahmp401_parms/GENPARM.TBL`).
- **Test isolé sans modification Fortran :** créer `GENPARM_slope035.TBL` (`0.1 → 0.35`, classe de pente 4 Noah-MP) et lancer `R3_SCHAAKE96_SLOPE035` sur `2013–2020` (3 ans d'équilibrage + 5 ans d'évaluation). Ce test dira directement si un drainage intermédiaire (`SLOPE = 0,25–0,35`) permet de réduire le déficit sur Sidi Jabeur/Sebou **sans** perdre la qualité exceptionnelle des étiages JJAS.

---

## 3. Hiérarchisation actualisée des processus non représentés dans Noah-MP–HyMAP

| Rang | Processus non / mal représenté | Bassins les plus affectés | Niveau de preuve (après `2016–2020`) | Signature quantitative démontrée (`2016–2020`) |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Géométrie hydraulique globale HyMAP-3 en milieu semi-aride** (`rivhgt=0,50 m`, `rivman=0,104`, `rivwth_merged`) | Bouregreg, Sebou, Gharb | **Démontré (H8.1, H8.2 & H9 5 ans)** | `< 50 %` de récessions reproduites sur 5 ans pour **les 4 schémas** sous `HyMAP-3 FP1` (`27,6–47,9 %` vs `53,4–71,2 %` sous `HyMAP-2 L0`), `ΔKGE = −0,21` à `−0,30` |
| **2** | **Hydrogéologie karstique et sources pérennes du Moyen Atlas** | Haut-Sebou (`Azzaba`, `Ain Timedrine`, `Pont de Mdez`, `Pont Ait Aissa`) | **Fortement étayé + hypothèse hydrogéologique** | Déficit permanent sur 5 ans quel que soit le schéma (`−35 %` BATS à `−76 %` Schaake96), débits d'été observés `~4–6 m³/s` à Azzaba impossibles sans aquifère karstique |
| **3** | **Incertitude des précipitations orographiques et en années sèches** | Moyen Atlas (`ERA5` `+28 %` vs `IMERG`), Bouregreg `2019–2020` | **Démontré (H4 & H9.1)** | Écart `146–362 mm/an` dans le Haut-Sebou ; décrochage IMERG `−20 %` à `−37 %` sur Bouregreg en `2019–2020` |
| **4** | **Irrigation agricole, prélèvements et évaporation en lit / barrages** (`crop=0`, `reservoir=0`, `evap=none`) | Plaine du Gharb, périmètres Sebou/Bouregreg, oueds intermittents | **Démontré indirectement (WaPOR `2018–2020`) + structurel** | Inversion du biais ET face à WaPOR en `2019–2020` sur les 4 schémas ; impossibilité pour tous les schémas de simuler `0` jour d'assec strict `Q ≤ 0,10 m³/s` (`0 j` simulés vs `420–617 j` observés) |
| **5** | **Précision numérique `float32` sur le réservoir `WA ≈ 4 800 mm` de `SIMGM`** | Mailles semi-arides sous `SIMGM` (`opt_run=1`) | **Démontré dans le code Fortran (`L8361/8459`)** | Résidu de fermeture `−1,88` à `−5,86 mm/an` (jusqu'à `3,05 %` de `P` en `2020`) par troncature sub-ULP (`half-ULP = 0,000244 mm/pas`), absent sous `R2–R4` (`≤ 0,43 mm/an`) |
| **6** | **Pédologie `5 km`, encroûtement superficiel (Horton) et neige sous-maille** | Têtes de bassin `> 1 800 m` et bassins marneux/schisteux | **Hypothèse physique** | Sous-estimation des pics instantanés de crue sur sols encroûtés et déphasage nival printanier dans le Haut-Sebou |

---

## 4. Protocole de qualification de `HyMAP-3 Faster` (non installé, non exécuté)

L'inspection de `src/lisf/lis/routing/HYMAP3_router/` confirme que **`HyMAP-3 Faster` n'est pas installé ni compilé** dans le dépôt actuel. Aucune installation ni compilation n'est effectuée à ce stade.

Lorsque `HyMAP-3 Faster` sera disponible (étape `P2`, prioritaire avant les simulations EnKF d'ensemble `20–50 membres`), sa qualification suivra un protocole reproductible en **3 étapes strictes** :
1. **Non-régression physique (`2017–2018`, schéma `SIMTOP`, même LDT, même `Qs/Qsb` remappé, pas `15 mn`) :**
   - Conservation de masse par stocks instantanés de restarts : `|Vin − Vout − ΔS_inst| / Vin < 0,05 %`.
   - Écart volumique global vs `HyMAP-3 standard` : `|ΔVout| / Vin < 0,05 %` ; écart sur pics de crue aux 10 stations ABH : `|ΔQ_max| < 0,5 %` ; zéro `NaN` et zéro débit négatif en mode `kinematic`.
2. **Reproductibilité restart (`2018-01` + `2018-02` chaînés vs continu `2018-01..02`) :** écart `< 10⁻⁵ m³/s` sur `Streamflow_tavg` et stocks `RiverStor`/`FloodStor`.
3. **Benchmark de passage à l'échelle HPC (`16`, `32`, `64` cœurs) :** comparaison du walltime, du pic mémoire RSS et des CPU-heures face aux références mesurées en H8.2 (`11,7 min` sur 16 cœurs pour 2 ans en `kinematic`, `40 min` en `local inertia FP1`) afin de dimensionner le coût des 20–50 membres EnKF sur `2016–2020`.
