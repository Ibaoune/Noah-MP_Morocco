# H8.2 — Provenance des paramètres hydrauliques, sensibilités HyMAP-3 et décision routeur

**Date :** 2 décembre 2026  
**Branche Git :** `hydro-ref-hymap3`  
**Scripts reproductibles :**
- `experiments/NorthMor/h8_2_hydraulics/scripts/h8_2_ab_provenance_and_cells.py` (H8.2-A & H8.2-B)
- `experiments/NorthMor/h8_2_hydraulics/scripts/h8_2_cde_evaluate.py` (H8.2-D & H8.2-E, Job SLURM `8478869`)

---

## 1. H8.2-A — Provenance exacte des paramètres LDT (`lis_input_corrigee.d01.nc`)

L'audit binaire par binaire des 24 fichiers natifs `big-endian` fournis par Augusto Getirana (`data/Hymap_params_from_Augusto/extracted/lis_param/`) face à `lis_input.d01.nc` et `lis_input_corrigee.d01.nc` (`H8_2_A_parameter_provenance_table.csv`) démontre **l'absence totale d'erreur de préparation LDT** (`max|bin - LDT| = 0,0` sur tous les champs hydrauliques ; seul `HYMAP_baseflow_time_delay` a été divisé par `86400`, variable inactive sous `linres=0`). Toutes les anomalies hydrauliques proviennent des lois empiriques globales appliquées au contexte semi-aride marocain :

| Variable LDT | Binaire natif | Min / Médiane / Max | Diagnostic de provenance exact |
| :--- | :--- | :---: | :--- |
| `HYMAP_river_height` | `lis_rivhgt_005.bin` | `0,50 / 0,50 / 0,554 m` | Loi allométrique globale `H = max(0,50 ; 0,04853 · Qref^0,50)`. En climat semi-aride (`Qref` médian `0,044 m³/s`), **99,94 % des mailles (15 927 / 15 937)** butent sur le plancher `0,50 m` (seules 10 mailles à l'exutoire du Bas-Sebou dépassent `0,50 m`). |
| `HYMAP_river_roughness` | `lis_rivman_005.bin` | `0,1015 / 0,1042 / 0,1042` | Liée linéairement à `rivhgt` : comme `rivhgt = 0,50 m`, **`rivman` reste bloqué au plafond de tête de bassin `0,10416` sur 99,94 % des mailles**. |
| `HYMAP_floodplain_roughness` | `lis_fldman_005.bin` | `0,035 / 0,0411 / 0,0780` | Table d'occupation du sol (sol nu/broussaille/culture semi-aride). L'inversion `rivman > fldman` (`0,104 > 0,041`) partout n'est pas un choix physique délibéré mais un effet collatéral du blocage de `rivhgt` à `0,50 m`. |
| `HYMAP_river_width` | `lis_rivwth_merged_005.bin` *(vs `lis_rivwth_005.bin`)* | `5,0 / 5,0 / 14 264 m` | La loi allométrique pure `W = max(5 ; 13 · Qref^0,50)` donne `37,4 m` à Lalla Chafia, `33,8 m` à Sidi Jabeur, `45,0 m` à Azzaba et `68,3 m` dans le Gharb `(89,74)`. La fusion satellitaire/GRWL **rétrécit le chenal d'un facteur 2,5× à 6×** aux stations (`13,2 m` LC, `13,6 m` SJ, `12,8 m` Azzaba, `11,5 m` Gharb) et **gonfle `Dar El Hamra` à `884,5 m`** (artefact plan d'eau/retenue). |
| `HYMAP_grid_area` | `lis_grarea_005.bin` | `0,02 / 20,42 / 178,88 km²` | Aire de sous-bassin unitaire MERIT IHU ; sa somme sur chaque bassin D8 reproduit `HYMAP_drain_area` (`lis_uparea_005.bin`) à **±0,25 %**. Ce n'est **pas** une erreur LDT. |
| `HYMAP_floodplain_height[0]` | `lis_fldhgt_merged_005.bin` | `0,1 / 22,0 / 514,0 m` | Premier décile topographique MERIT au-dessus de la berge (`40–67 m` dans les vallées encaissées du Bouregreg). |

---

## 2. H8.2-B — Diagnostic ciblé 5 mailles : `HyMAP-2 L0` vs `HyMAP-3 FP1` (SIMGM, 2018)

Sans aucun double comptage (`Streamflow = Q_chenal + FloodQ` ; `Q_chenal` reconstruit exactement par différence `Streamflow - FloodQ`, vitesses et largeurs reconstruites explicitement distinguées des sorties brutes dans `H8_2_B_five_cells_diagnostic_2018.csv`) :

| Maille (row, col) | Modèle | `Q_tot` moy / max (m³/s) | Part `FloodQ` (%) | `FloodStor` moy / max (Mm³) | Temps résidence méd. `τ_cell` (j) | Mécanisme physique démontré |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Lalla Chafia** `(75,71)` | `H2_L0` | 7,98 / **68,90** | 73,5 % | 0,08 / 0,39 | **0,263 j** | Crue évacuée rapidement via chenal + plaine (`flddph1 = 2,61 m`) |
| **Lalla Chafia** `(75,71)` | `H3_FP1` | 7,94 / **20,83** | 20,0 % | **1,47 / 3,07** | **2,478 j (×9,4)** | Sur-stockage massif (×7,8) dans le bin 1 de plaine sous `H3_FP1` |
| **Sidi Jabeur** `(71,71)` | `H2_L0` | 3,93 / **31,77** | 54,7 % | 0,04 / 0,19 | **0,287 j** | Transit fluide malgré berge `0,50 m` |
| **Sidi Jabeur** `(71,71)` | `H3_FP1` | 3,89 / **5,96** | 9,8 % | **0,94 / 1,54** | **3,098 j (×10,8)** | Atténuation extrême (−81 % sur le pic) par rétention en plaine |
| **Azzaba** `(75,108)` | `H2_L0` / `H3_FP1` | 2,57 / 11,5 → 5,5 | 18,9 → 0,6 % | 0,08 → 0,74 (max) | 0,257 → 0,304 j | Même mécanisme en crue, moindre sur moyenne annuelle |
| **Gharb** `(89,74)` | `H2_L0` / `H3_FP1` | 25,8 / 81,6 → 63,3 | 98,5 / 98,0 % | 4,47 → 6,47 (moy) | 2,068 → 3,537 j | Forte rétention naturelle de plaine amplifiée sous H3 |
| **Dar El Hamra** `(75,112)` | `H2_L0` / `H3_FP1` | **0,562 / 2,528** | **0,0 / 0,0 %** | **0,000 / 0,000** | **1,999 / 1,999 j** | **Strictement identique** (zéro débordement car `rivwth = 884,5 m`) — preuve causale directe du rôle exclusif du débordement ! |

---

## 3. H8.2-C & H8.2-D — Matrice expérimentale parcimonieuse (10 runs) et résultats physiques

Aucune modification du fichier LDT original (`lis_input_corrigee.d01.nc`) ; copies isolées dans `experiments/NorthMor/h8_2_hydraulics/ldt_exp/` :
- **Vague 1 (6 runs sur `SIMTOP` & `BATS`) :**
  1. `H3_KINE_HGT` (`8476876`, `8476877`) : `kinematic`, `FP1`, **uniquement `HYMAP_river_height`** relevé selon allométrie physique $H = \max(0,50,\; 0,80 \cdot Q_{\text{ref}}^{0,39})$ (`1,82 m` LC, `1,69 m` SJ, `2,11 m` Azzaba, `2,92–5,35 m` Gharb).
  2. `H3_INER_FP1` (`8476890`, `8476891`) : `"local inertia"`, `adaptive`, `cadp=0.5`, `FP1`, LDT original.
  3. `H3_INER_FP2` (`8476892`, `8476893`) : `"local inertia"`, `adaptive`, `cadp=0.5`, `FP2` (`HYMAP3_merge_river_floodplain`), LDT original.
- **Vague 2 (4 runs, max 4 respecté) :**
  4. `H3_KINE_HGT` étendu à **`SIMGM` & `Schaake96`** (`8478846`, `8478847`) → **les 4 schémas testés sur `H3_KINE_HGT`**.
  5. `H3_KINE_MAN` (`8478848`, `8478849`) : `kinematic`, `FP1`, **uniquement `HYMAP_river_roughness = 0,035`** (LDT isolé `lis_input_h82_rivman.d01.nc`, `rivhgt = 0,50 m` inchangé) sur `SIMTOP` & `BATS`.

### 3.1. Conservation de masse exacte (stocks instantanés de restarts), stabilité numérique et stocks (`H8_2_D1b` & `H8_2_D1c`)

> **Correction méthodologique (Section 3, Job `8479322`, `h8_2_restart_balance.py`) :** Le premier calcul (`H8_2_D1`) utilisait les moyennes journalières `RiverStor_tavg` et `FloodStor_tavg` aux bornes annuelles. La fermeture volumique a été **recalculée sans relancer de simulation** à partir des **stocks instantanés des restarts** (`RIVSTO + FLDSTO + RNFSTO + BSFSTO` à `201712312345` et `201812312345`, sans jamais double-compter `FloodQ` puisque `Streamflow_tavg = Q_chenal + FloodQ`). Pour `Local Inertia`, les débits négatifs ont été distingués entre **débits inverses physiquement admissibles** (critère heuristique `|Q|·86400 ≤ RiverStor + FloodStor` de la maille) et **valeurs numériquement invalides / non physiques** (`NaN`, `Inf` ou vidange excédant le stock de la maille).

| Config | Schéma | Walltime (min) | `|ε_inst|` exact (%) *(vs `*_tavg`)* | `dS_inst` (Mm³) | `n_neg` (admissible / invalide) | `FloodStor` moy (Mm³) | Statut technique |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `H2_L0` | SIMGM | — | **0,000 %** *(0,012 %)* | +24,74 | 0 (0 / 0) | **249,8** | Référence hydrométrique provisoire |
| `H3_KINE_FP1` | 4 schémas | ~12 | **0,000–0,001 %** *(0,007–0,025 %)* | −29,7 à +289,1 | 0 (0 / 0) | 646–1285 | Réf. technique H3 (LDT original) |
| `H3_KINE_FP0` | SIMTOP / BATS | ~12 | **0,001–0,002 %** *(0,032–0,037 %)* | +2644,9 / +4003,8 | 0 (0 / 0) | **5456–7095** | **REJETÉ (H8.1, piège statique)** |
| `H3_KINE_HGT` | 4 schémas | 11,7 | **0,000–0,001 %** *(0,010–0,064 %)* | −74,2 à +60,7 | 0 (0 / 0) | **176–514 (−60 à −73 %)** | **Sensibilité exploratoire valide** |
| `H3_KINE_MAN` | SIMTOP / BATS | 12,1 | **0,000 %** *(0,004–0,019 %)* | −33,9 / +84,2 | 0 (0 / 0) | **617–688 (−48 %)** | **Sensibilité exploratoire valide** |
| `H3_INER_FP1` | SIMTOP / BATS | 40,0 | **0,023–0,036 %** *(5,2–6,7 Mm³)* | +438,7 / +617,5 | 1368 (1360 / **8**) ; 1827 (1814 / **13**) | **1775–2013 (+49 à +57 %)** | **REJETÉ (`fslpmax=1e-5` bloque ; 99,3 % inverses admissibles, 0 NaN)** |
| `H3_INER_FP2` | SIMTOP / BATS | 85–112 | **2,608–6,948 %** *(477–1598 Mm³)* | +17 236 / +20 844 | 29408 (29405 / **3**) ; 23588 (23588 / 0) | **20 796–25 122** | **ÉCHEC HYDRAULIQUE TOTAL (`Q=0` Bouregreg, non-conservation masse, 37–38 % vol. inverse/Vout)** |

- **Résultat clé :** Sur toutes les configurations `kinematic`, la fermeture volumique avec stocks instantanés de restarts est **exacte à `≤ 0,002 %` (`≤ 0,28 Mm³` sur 11–23 km³)**. Sous `H3_INER_FP1`, 99,3 % des débits négatifs correspondent à des inversions de remous physiquement admissibles (`0` NaN, résidu `0,023–0,036 %`), mais le plafond `fslpmax = 1e-5` dégrade fortement les crues et le stockage. Sous `H3_INER_FP2`, l'échec de conservation de masse (`2,61 %–6,95 %`) et le blocage total des débits (`Q = 0 m³/s` sur Bouregreg) restent intégralement confirmés.

### 3.2. Performance hydrométrique Bouregreg (crues, deux bords de fenêtre, récessions) (`H8_2_D3`–`D6`)

| Station / Schéma | Config | `KGE_ann` | `r_ann` | `Qmax` (obs: 199 / 349) | Ratio pic méd. (5 crues) | Lag méd. (j) | Bords (G/D) | Récessions valides (`non-mono`) | `τ_sim/τ_obs` méd. |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LC — SIMTOP** | `H2_L0` | **+0,593** | **0,777** | 140,4 | 0,624 | **0,0** | 0/0 | **10/12 (0)** | **2,08** |
| **LC — SIMTOP** | `H3_KINE_FP1` | +0,235 | 0,418 | 57,5 | 0,289 | +6,0 | 0/1 | 9/12 (3) | 2,85 |
| **LC — SIMTOP** | `H3_KINE_HGT` | +0,342 | 0,528 | 69,2 | 0,399 | +3,0 | 0/0 | 8/12 (1) | 2,27 |
| **LC — SIMTOP** | **`H3_KINE_MAN`** | **+0,437** | **0,646** | **84,6** | **0,425** | +3,0 | **0/0** | **10/12 (0)** | **2,23** |
| **LC — SIMTOP** | `H3_INER_FP1` | +0,107 | 0,276 | 50,1 | 0,252 | +10,0 | 0/3 | 7/12 (5) | 3,17 |
| **LC — Schaake96** | `H2_L0` | **+0,569** | 0,589 | 187,6 | 0,686 | −1,0 | 0/0 | **10/12 (0)** | 2,27 |
| **LC — Schaake96** | `H3_KINE_FP1` | +0,277 | 0,433 | 52,3 | 0,263 | +5,0 | 0/0 | 8/12 (0) | 2,58 |
| **LC — Schaake96** | `H3_KINE_HGT` | +0,370 | 0,491 | 57,8 | 0,400 | +3,0 | 0/0 | **10/12 (0)** | 2,33 |
| **LC — BATS** | `H2_L0` | +0,138 | 0,705 | 293,4 | 1,349 | 0,0 | 0/0 | 8/12 (0) | 2,12 |
| **LC — BATS** | `H3_KINE_FP1` | +0,212 | 0,583 | 124,2 | 0,522 | +3,0 | 0/0 | 10/12 (2) | 3,07 |
| **LC — BATS** | `H3_KINE_HGT` | +0,241 | 0,632 | 134,8 | 0,668 | +4,0 | 0/0 | 7/12 (1) | 2,76 |
| **LC — BATS** | **`H3_KINE_MAN`** | **+0,268** | **0,732** | **172,5** | **0,829** | +2,0 | **0/0** | 7/12 (**0**) | **1,49** |
| **SJ — SIMTOP** | `H2_L0` / `FP1` / `HGT` / `MAN` | **+0,191** / −0,225 / −0,059 / −0,125 | **0,675** / 0,121 / 0,332 / 0,234 | 70,6 / 22,4 / 23,1 / 28,7 | 0,216 / 0,064 / 0,111 / 0,094 | 0 / +9 / +6 / +7 | 0/0 vs 0/2 | 7 / 3 / 6 / 5 | 4,77 / 6,92 / 7,79 / 4,00 |
| **SJ — BATS** | `H2_L0` / `FP1` / `HGT` / `MAN` | **+0,476** / −0,032 / +0,086 / +0,088 | **0,652** / 0,268 / 0,389 / 0,373 | 185,8 / 36,3 / 37,0 / 53,6 | 0,403 / 0,104 / 0,146 / 0,150 | 0 / +3 / **0** / +4 | 0/0 | 6 / 4 / 6 / 4 | 2,37 / 3,05 / 3,98 / 7,04 |

**Stabilité du classement des schémas (`H8_2_D7_scheme_ranking_stability_2018.csv`) :** Sur **toutes** les configurations hydrauliques valides (`H2_L0`, `H3_KINE_FP1`, `H3_KINE_HGT`, `H3_KINE_MAN`), `SIMGM` est systématiquement dernier sur les crues et le bilan Sebou, `BATS` domine le Sebou et les pics, `Schaake96` domine les étiages, et `SIMTOP` présente le meilleur compromis global. Le diagnostic Noah-MP n'est donc **pas** un artefact du routeur.

**Limite de validation indépendante :** aucune donnée indépendante d'extension de crue (Sentinel-1, JRC GSW) n'est disponible dans `data/validation/` pour valider directement `FloodedFrac` et `FloodStor`.

---

## 4. H8.2-E — Décision routeur (sur les 7 critères imposés)

1. **Pourquoi aucune variante HyMAP-3 à 1 paramètre ne remplace encore `HyMAP-2 L0` :**
   - `H3_KINE_HGT` (`−60 %` à `−73 %` de `FloodStor`) et `H3_KINE_MAN` (`−48 %` de `FloodStor`, `LC KGE SIMTOP = +0,437`, zéro récession non-monotone) prouvent que **`rivhgt = 0,50 m` et `rivman = 0,10416` contribuent chacun pour environ moitié** à la sur-atténuation de HyMAP-3, tandis que `local inertia FP1` (`fslpmax = 1e-5`) et `FP2` (blocage total) aggravent la situation.
   - Toutefois, **aucune des deux variantes isolées ne rattrape totalement `HyMAP-2 linres=0`** (`LC KGE = +0,593`, `lag = 0 j`, `SJ KGE BATS = +0,476`), et combiner arbitrairement `rivhgt + rivman + rivwth` sans validation satellitaire des zones inondées ni retour d'Augusto Getirana relèverait d'une calibration ad hoc non souhaitée.
2. **Décision retenue (double référence explicite et transparente) :**
   - **Référence comparative / hydrométrique provisoire :** **`HyMAP-2 linres=0`** (`H2_L0`, LDT original non modifié), meilleur sur la dynamique de crue (`0 j` de retard), les récessions et l'absence de sur-rétention artificielle.
   - **Référence technique HyMAP-3 (LDT original non modifié) :** **`HyMAP-3 kinematic, linres=0, FP1`** (`H3_KINE_FP1`), accompagnée de la **variante de sensibilité documentée `H3_KINE_HGT` / `H3_KINE_MAN`** en attente de la révision amont des paramètres hydrauliques semi-arides avec Augusto Getirana (`docs/AUGUSTO_HYMAP_TECHNICAL_NOTE.md`).
   - **Configurations définitivement rejetées :** `H3_KINE_FP0`, `H3_INER_FP1` (sur LDT original) et `H3_INER_FP2`.

---

## 5. Note de travail — Priorités (`P0` / `P1` / `P2`)

- **P0 :** Partager `docs/AUGUSTO_HYMAP_TECHNICAL_NOTE.md` (après validation utilisateur) pour clarifier la régénération de `rivhgt`, `rivman` et `rivwth` pour les bassins semi-arides marocains et investiguer le blocage de `local inertia + FP2`.
- **P1 :** Lorsque de nouveaux paramètres HyMAP-3 semi-arides cohérents (non calibrés sur 2018) seront fournis, exécuter un test combiné `rivhgt + rivman + rivwth` sur les 4 schémas.
- **P2 :** Acquérir un produit d'extension de crue indépendant (JRC Global Surface Water / Sentinel-1) dans la plaine du Gharb pour valider directement `FloodedFrac`.
