# Configuration Open-Loop de référence Noah-MP–HyMAP pour le Maroc (NorthMor)

**Statut explicite :** **`PROVISOIRE — EN ATTENTE DE VALIDATION MULTI-ANNUELLE H8.3 (2016–2020) ET RÉVISION PARAMÈTRES HYMAP-3 SEMI-ARIDES`**  
**Date :** 2 décembre 2026  
**Branche Git :** `hydro-ref-hymap3`

---

## 1. Décision de configuration (état actuel vs état cible validé)

| Composante | Configuration retenue (statut actuel) | Statut | Condition pour passage à `VALIDÉE` |
| :--- | :--- | :---: | :--- |
| **Modèle de surface** | **Noah-MP 4.0.1** (LISF, 5 km `121×181`, 15 mn, 4 couches `0,1/0,3/0,6/1,0 m`, phénologie dynamique `dveg=2`, `crop=0`) | **VALIDÉE** | Inchangée |
| **Schéma hydrologique principal** | **`R2 — SIMTOP` (`opt_run = 2`)** *(meilleur compromis Pareto sur 3 routeurs)* | **PROVISOIRE** | Exécution et validation 2016–2020 via chaînes H8.3 (en particulier années sèches 2017, 2019–2020) |
| **Schéma secondaire étiages** | **`R3 — Schaake96` (`opt_run = 3`)** *(spécialiste étiages JJAS & récessions)* | **PROVISOIRE** | Comparaison 2016–2020 face à `SIMTOP` (+ test optionnel `SLOPE=0,35` H11.2) |
| **Benchmark historique DA** | **`R1 — SIMGM` (`opt_run = 1`)** (`SPINUP_OPL` + `OPL_noirr_2016_2020`) | **VALIDÉE (archive)** | Conservé intact comme référence de continuité pour l'assimilation SMAP |
| **Forçages météorologiques** | **MERRA-2** (température, rayonnement, vent, humidité, `lapse-rate`) + **GPM IMERG V07B Final** (précipitations, `overlay`) | **VALIDÉE (réf. commune)** | Sensibilité ERA5/MSWEP différée en H11.1 (ne pas rompre la comparabilité historique) |
| **Routeur hydrométrique comparatif** | **HyMAP-2 (`linres = 0`, `15 mn`, LDT original `lis_input_corrigee.d01.nc`)** | **PROVISOIRE (réf. hydrométrique)** | Meilleure dynamique de crue (`0 j` lag), récessions et stockage réaliste en attendant révision LDT HyMAP-3 |
| **Routeur technique HyMAP-3** | **HyMAP-3 (`kinematic`, `linres = 0`, `FP1`, LDT original)** *(sensibilités `H3_KINE_HGT` & `H3_KINE_MAN` documentées)* | **PROVISOIRE (réf. technique)** | Régénération amont de `rivhgt`, `rivman`, `rivwth` semi-arides avec Augusto Getirana (`docs/AUGUSTO_HYMAP_TECHNICAL_NOTE.md`) |

---

## 2. Paramètres exacts et fichiers de référence

- **Template LISF Noah-MP (H8.3) :** `experiments/NorthMor/h8_3_multiyear_ref/templates/lis_h83_noahmp.config.template`
  - Domaine LDT LSM : `./data/lis_input/lis_input_NorthMor_5km.nc` (`121×181`, `0,05°`).
  - Tables paramètres : `./data/land_params/noahmp401_parms/{VEGPARM,SOILPARM,GENPARM,MPTABLE}.TBL` (non modifiées).
  - Décomposition MPI : `4 × 8 = 32` cœurs (`OMP_NUM_THREADS=1`).
- **Orchestrateur spin-up & OPL 2005–2020 :** `experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py`
  - Spin-up propre au schéma : `2005-01-01 → 2016-01-01` (11 ans, coldstart `SMC=0.20`, `LAI=0.5`, `T=288 K`) ; `WA`/`WT` sont inactifs (fantômes) sous `SIMTOP`/`Schaake96`/`BATS`.
  - Production Open-Loop : `2016-01-01 → 2021-01-01` (5 ans, `restart interval: 1mo`, sortie `1da`).
- **LDT routage HyMAP (original intact) :** `experiments/NorthMor/routing/ldt_hymap/lis_input_corrigee.d01.nc` (`120×180`, `0,05°`).
  - **Configurations HyMAP-3 formellement interdites / rejetées :** `floodplain dynamics = 0` (`FP0`), `local inertia + FP1` sur LDT original, et `local inertia + FP2` (échec hydraulique total).

---

## 3. Protocole de contrôle qualité obligatoire pour tout nouveau run

1. **Complétude :** 365/366 fichiers `LIS_HIST` par an, zéro `NaN`/`Inf` sur mailles actives.
2. **Continuité restart :** vérification de `LIS_RST_NOAHMP401_YYYY01010000.d01.nc` à chaque jonction annuelle.
3. **Conservation de masse HyMAP :** `|Vin − Vout − ΔS| / Vin < 0,05 %` et zéro débit négatif en mode `kinematic`.
4. **Règle d'assimilation SMAP (future phase) :** toute assimilation sur `SIMTOP` (ou `Schaake96`) exige le recalcul complet des **CDF 2016–2020 propres au schéma** à partir de son run Open-Loop H8.3.
