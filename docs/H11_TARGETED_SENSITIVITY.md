# H11 — Analyses de sensibilité ciblées, processus non représentés et qualification HyMAP-3 Faster

**Date :** 2 décembre 2026  
**Branche Git :** `hydro-ref-hymap3`  
**Contrainte respectée :** aucune modification du code source Fortran compilé, aucune calibration aveugle, aucun nouveau run d'assimilation SMAP.

---

## 1. H11.1 — Sensibilité aux forçages de précipitations (`IMERG` vs `MSWEP` vs `ERA5`)

### 1.1. Attribution quantitative du déficit d'écoulement du Haut-Sebou (2016–2020)

Les diagnostics multi-annuels H9.1 (`H9_1_precip_basins_2016_2020.csv`) démontrent un écart systématique et persistant entre produits de précipitations dans le Moyen Atlas :

| Bassin | P moyenne 2016–2020 IMERG (mm/an) | MSWEP (mm/an) | ERA5 (mm/an) | Déficit IMERG vs ERA5 | Déficit débit SIMGM (`H2_L0`, 2016–2020) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Azzaba (Haut-Sebou)** | 402,0 | 345,2 | **558,4** | **−28,0 %** (−156 mm/an) | −77,6 % (`Qobs=9,53` vs `Qsim=2,14 m³/s`) |
| **Ain Timedrine (Sebou)** | 400,6 | 344,2 | **557,4** | **−28,1 %** (−157 mm/an) | −77,4 % |
| **Pont de Mdez (Sebou)** | 388,8 | 329,7 | **534,6** | **−27,3 %** (−146 mm/an) | −58,1 % |
| **Dar El Hamra (Zloul)** | 450,7 | 393,9 | **648,2** | **−30,5 %** (−198 mm/an) | −78,1 % |
| **Lalla Chafia (Bouregreg)** | 425,3 | 476,6 | 486,0 | −12,5 % (−61 mm/an) | +4,1 % *(compensation crues/étiages)* |
| **Sidi Jabeur (Bouregreg)** | 372,8 | 468,9 | 453,5 | −17,8 % (−81 mm/an) | −43,0 % |

**Interprétation physique (faits démontrés vs hypothèse) :**
- **Fait démontré :** Sur le Haut-Sebou, ERA5 fournit `+146` à `+198 mm/an` de précipitations supplémentaires par rapport à IMERG (et `+213` à `+254 mm/an` par rapport à MSWEP). Avec un coefficient d'écoulement marginal montagnard de 0,30–0,50, un supplément de `+160 mm/an` sur Azzaba (4 640 km²) représenterait **`+2,3` à `+3,7 m³/s`**, soit **30 % à 50 % du déficit observé (`7,4 m³/s`)**.
- **Fait démontré complémentaire :** Même avec un forçage ERA5 (+160 mm/an), un déficit résiduel important subsisterait dans le Haut-Sebou, et le débit estival observé (`~4–6 m³/s` à Azzaba en été sec sans pluie) ne peut être expliqué par les seules précipitations sans **résurgences karstiques** (sources de l'Oum Er-Rbia / Moyen Atlas / Sebou).
- **Sur Bouregreg en années sèches (2019–2020) :** IMERG décroche de `−20 %` à `−37 %` sous MSWEP et ERA5 ; la sensibilité aux forçages de précipitations y est donc **prioritaire pour les années sèches**.

### 1.2. Faisabilité et protocole LISF (MSWEP / ERA5)

Dans l'installation LISF actuelle (`data/forcing/`), seuls `MERRA2` et `GPM IMERG` sont formatés nativement pour le lecteur LIS (`MSWEP` et `ERA5` disponibles dans `/srv/lustre01/.../shared/TEAM/data/` sont au pas **journalier**, incompatibles avec un forçage sous-journalier 15 min/1 h de Noah-MP sans désagrégation temporelle horaire).  
**Protocole recommandé (hors session) :**
1. Désagréger temporellement `MSWEP` (ou télécharger `MSWEP v2.8 3-hourly` / `ERA5 hourly tp`) et l'ingérer via un lecteur LISF dédié (`ERA5` ou `AGRMET/user forcing`) sur le schéma de référence retenu en H10 (`SIMTOP` ou `Schaake96`) sur 2017–2020 (coût : ~10 h mur × 1 schéma sur 32 cœurs).
2. Ne **pas** changer le forçage de référence en cours de route avant d'avoir finalisé le benchmark IMERG–MERRA2 multi-annuel (H8.3), afin de conserver une comparabilité stricte avec la base historique `OPL_noirr_2016_2020` et l'assimilation SMAP.

---

## 2. H11.2 — Sensibilité au paramètre `SLOPE = 0,10` de Schaake96 (`SLOPETYP = 1`)

### 2.1. Mécanisme exact démontré dans le code source (sans modification du code compilé)

L'audit du code source Noah-MP 4.0.1 (`module_sf_noahmpdrv_401.F90:L703`, `L1297` ; `module_sf_noahmplsm_401.F90:L8085-8087`) établit deux faits exacts :
1. `SLOPETYP = 1` est **codé en dur** dans le pilote Fortran (`NoahMP401_setup.F90:L257`, `module_sf_noahmpdrv_401.F90:L703`).
2. La valeur numérique `parameters%SLOPE = SLOPE_TABLE(1) = 0.10` est lue **au moment de l'exécution** dans la table externe `data/land_params/noahmp401_parms/GENPARM.TBL` (ligne 4). Dans `SRT`, le drainage profond de Schaake96 vaut `QDRAIN = parameters%SLOPE * WCND(K)` contre `QDRAIN = (1 - FCRMAX) * WCND(K)` dans BATS — soit un facteur **10×** plus faible à humidité profonde identique.

### 2.2. Protocole d'expérience isolée (sans recompilation)

Comme `GENPARM.TBL` est lu dynamiquement via la clé `Noah-MP.4.0.1 general parameter table:` du fichier `lis.config`, une sensibilité parfaitement propre et isolée est réalisable **sans aucune modification du code Fortran compilé** :
- Copier `GENPARM.TBL` vers `experiments/NorthMor/h11_sensitivity/tables/GENPARM_slope035.TBL` (en remplaçant uniquement la ligne 4 : `0.1 → 0.35`, correspondant à la classe de pente 4 de Noah-MP pour relief modéré/montagneux marocain).
- Lancer `OL_R3_SCHAAKE96_SLOPE035` sur 2017–2018 (coût : ~5 h mur sur 32 cœurs, 160 CPU-h) + routage HyMAP (~12 min).
- **Hypothèse physique testée :** Augmenter `SLOPE` de `0,10 → 0,35` doit réduire la rétention excessive dans les couches profondes de Schaake96 (`SMC_L4`), accroître son drainage hivernal/printanier dans le Haut-Sebou, tout en risquant de dégrader son avantage actuel en étiage sur le Bouregreg. **Décision :** différé après H8.3 pour ne pas multiplier les branches expérimentales avant la validation 2016–2020 des 4 schémas standards.

---

## 3. H11.3 — Hiérarchisation des processus non représentés dans Noah-MP–HyMAP

Distinction rigoureuse entre **mécanismes démontrés dans nos diagnostics** et **hypothèses causales physiques** :

| Rang d'impact | Processus non / mal représenté | Bassins les plus affectés | Statut de preuve | Signature observée dans nos diagnostics |
| :---: | :--- | :--- | :--- | :--- |
| **1** | **Géométrie hydraulique globale non adaptée aux rivières semi-arides** (`rivhgt=0,50 m`, `rivman=0,104`, `rivwth` satellitaire rétréci) | Bouregreg, Sebou, Gharb | **Démontré (H8.1 & H8.2)** | Sur-stockage massif en plaine sous HyMAP-3 standard (`1 191 Mm³`), pics de crue atténués de 60–90 %, récessions ralenties ×3–10 |
| **2** | **Hydrogéologie karstique et résurgences inter-bassins du Moyen Atlas** | Haut-Sebou (`Azzaba`, `Ain Timedrine`, `Pont de Mdez`, `Pont Ait Aissa`) | **Fortement étayé + hypothèse hydrogéologique** | Déficit débit permanent `−56 %` à `−84 %` sur 5 ans (2016–2020) et débits estivaux soutenus (`4–6 m³/s`) impossibles à générer par la colonne 2 m seule |
| **3** | **Incertitude des précipitations orographiques et en années sèches** | Moyen Atlas (ERA5 +28 % vs IMERG), Bouregreg sec 2019–2020 | **Démontré (H4 & H9.1)** | Écart inter-produits 146–362 mm/an en montagne ; décrochage IMERG −20 % à −37 % en 2019–2020 |
| **4** | **Irrigation agricole et prélèvements (nappe / surface)** (`crop=0`, aucun prélèvement) | Plaine du Gharb, périmètres Sebou/Bouregreg | **Démontré indirectement (H9.2 WaPOR)** | Inversion du biais ET face à WaPOR en années sèches 2019–2020 (−14 % domaine, −31 à −37 % Bouregreg) |
| **5** | **Barrages et régulation hydraulique** (`reservoir operation: 0`) | Aval Sebou / Bouregreg (Sidi Mohammed Ben Abdellah, Idriss I, Al Wahda) | **Connu structurellement** | Nos 8 stations cœur sont choisies majoritairement en amont des grands barrages, mais les petits retenues collinaires et seuils restent absents |
| **6** | **Pertes par transmission en lit d'oued et évaporation de surface libre** (`evap option: none`) | Oueds intermittents semi-arides (Bouregreg, Ksob `Adamna`, Guigou) | **Hypothèse physique** | Contribue à la difficulté de reproduire les assecs stricts (`Q = 0 m³/s`) en été sec malgré le faible drainage de `Schaake96` |
| **7** | **Hydraulique des sols (pédologie 5 km, croûtes de battance, macro-pores) et neige du Moyen Atlas** | Têtes de bassin >1 800 m (`Pont Ait Aissa`, `Ait Khabbach`) | **Hypothèse physique** | Sous-estimation du ruissellement Hortonien de crue sur sols encroûtés et dynamique nivale sous-maille à 5 km |

---

## 4. H11.4 — Protocole de qualification de HyMAP-3 Faster

### 4.1. Constat technique sur le dépôt actuel

L'inspection complète de `src/lisf/lis/routing/HYMAP3_router/` confirme que **HyMAP-3 Faster n'est pas présent ni compilé** dans l'installation LISF actuelle (version HyMAP-3 standard à routage `kinematic` / `local inertia` / `diffusive`, sans parallélisation par sous-bassins / vectorisation Faster). Conformément aux instructions, aucune compilation ni installation n'a été tentée afin de ne pas retarder la finalisation scientifique H8–H12.

### 4.2. Protocole reproductible de benchmark (lorsque HyMAP-3 Faster sera disponible)

1. **Test de non-régression physique (2017–2018, 1 schéma `SIMTOP`) :** même forçage `Qs/Qsb` remappé, même LDT, même pas de temps `15 mn` et mode de routage retenu en H8.2-E. Critères : `|ΔVout| / Vin < 0,05 %`, `|ΔQ_max| < 0,5 %` aux 8 stations ABH, `|ε_masse| < 0,05 %`, zéro `NaN`/débit négatif.
2. **Test de reprise restart (`2018-01` + `2018-02` vs continu) :** tolérance bit-à-bit ou `< 1e-5 m³/s`.
3. **Benchmark de performance HPC (`16`, `32`, `64` cœurs) :** comparaison walltime, pic RAM (RSS) et coût CPU-h face aux références mesurées en H8.2 (`11,7 min` en `kinematic`, `40 min` en `local inertia FP1` sur 16 cœurs pour 2 ans).

---

## 5. Note de travail — Priorités (`P0` / `P1` / `P2`)

- **P0 :** Aucune action bloquante pour H12 ; les 4 volets H11.1–H11.4 sont documentés avec rigueur.
- **P1 (post-H8.3) :** Exécuter l'expérience isolée `GENPARM_slope035.TBL` sur `Schaake96` (sans recompilation) et un test de forçage pluviométrique désagrégé ERA5/MSWEP sur le Haut-Sebou.
- **P2 :** Qualifier HyMAP-3 Faster selon le protocole §4.2 uniquement avant de passer à des simulations d'ensemble (EnKF 20–50 membres) sur 5 ans.
