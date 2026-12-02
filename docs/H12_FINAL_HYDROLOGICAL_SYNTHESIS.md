# H12 — Synthèse scientifique finale de l'évaluation hydrologique Noah-MP–HyMAP au Maroc (H0–H12)

**Date :** 2 décembre 2026  
**Projet :** `NoahMP_Morocco` (`experiments/NorthMor/`, branche `hydro-ref-hymap3`)  
**Question scientifique centrale :** *Quelle paramétrisation hydrologique de Noah-MP et quelle configuration de routage HyMAP permettent de représenter au mieux les crues, les étiages et les récessions des bassins marocains, tout en préservant la cohérence du cycle hydrologique avant l'assimilation de données SMAP ?*

---

## 1. De la qualification technique au diagnostic complet (H0–H8.1)

- **H0–H1 :** L'installation LISF existante, la conservation de masse (`|ε| < 0,03 %`), la reprise sur restart et l'aire unitaire MERIT IHU (`HYMAP_grid_area`, cohérente à `±0,25 %` avec `HYMAP_drain_area`) ont été qualifiées sans erreur de préparation LDT.
- **H2–H7 (+ révision ciblée) :** Sur l'année exploratoire 2018 (8 stations ABH), l'évaluation couplée précipitations (`IMERG`/`MSWEP`/`ERA5`), ET (`GLEAM v4.3a`/`WaPOR v3`), humidité du sol (`SMAP` D8 9 km/`ESA CCI`/`ASCAT`), `LAI`/`GRACE` et hydrométrie a mis en évidence le drainage estival excessif de `SIMGM`, le compromis de `SIMTOP`, l'avantage de `Schaake96` en étiage (dû au verrou `SLOPETYP=1 → SLOPE=0,10`), la forte productivité de `BATS`, mais aussi une **forte atténuation des pics sous HyMAP-3 standard (`FP1`)**.
- **H8.1 (`FP0` vs `FP1`) :** L'expérience `floodplain dynamics = 0` a prouvé que `HYMAP3_calc_fldstg_lev` reste appelé inconditionnellement et transforme la plaine en **piège latéral statique** (`FloodStor` ×5 à 5 456–7 095 Mm³). `FP0` a été définitivement rejeté.

---

## 2. Résolution du diagnostic hydraulique HyMAP-3 en contexte semi-aride (H8.2)

1. **Cause racine prouvée (zéro erreur LDT) :** Les lois globales d'Augusto Getirana appliquées aux faibles débits de référence semi-arides (`Qref` médian `0,044 m³/s`) bloquent `HYMAP_river_height` au plancher **`0,50 m`** et `HYMAP_river_roughness` au plafond **`0,10416`** sur **99,94 % des mailles (15 927 / 15 937)**, tandis que `lis_rivwth_merged_005.bin` rétrécit les chenaux principaux d'un facteur **2,5× à 6×** (et gonfle `Dar El Hamra` à `884,5 m`, où `H2_L0` et `H3_FP1` sont 100 % identiques faute de débordement).
2. **Preuve expérimentale (10 runs isolés en 2 vagues, zéro modification du LDT original) :**
   - `H3_KINE_HGT` (`rivhgt` allométrique seul, testé sur les 4 schémas) réduit `FloodStor` de **−60 % à −73 %** et améliore KGE, pics, retards et récessions sur tous les schémas (`|ε| ≤ 0,064 %`, 11,7 min).
   - `H3_KINE_MAN` (`rivman = 0,035` seul, `SIMTOP` & `BATS`) réduit `FloodStor` de **−48 %**, propulse `SIMTOP` à `KGE = +0,437` (`r = 0,646`, `10/10` récessions valides, `0` non-monotone) et `BATS` à `r = 0,732` / `τ_ratio = 1,49`.
   - `H3_INER_FP1` (`local inertia` + `FP1`) **aggrave** le stockage (`+49 %` à `+57 %`) à cause de `fslpmax = 1e-5` (`HYMAP3_model_core.F90:L424`).
   - `H3_INER_FP2` (`local inertia` + `FP2`) subit un **blocage hydraulique total** (`Q = 0 m³/s` sur Bouregreg, `FloodStor > 20 000 Mm³`, erreur de masse `2,6 %–6,9 %`) — anomalie majeure documentée dans `docs/AUGUSTO_HYMAP_TECHNICAL_NOTE.md`.
3. **Décision routeur (double référence transparente) :** Aucune variante HyMAP-3 à 1 paramètre n'égalant encore `HyMAP-2 linres=0` (`SIMTOP LC KGE = +0,593`, lag `0 j`), et en l'absence de validation indépendante des surfaces inondées (Sentinel-1/JRC GSW), nous retenons **`HyMAP-2 linres=0`** comme **référence hydrométrique comparative provisoire**, et **`HyMAP-3 kinematic FP1` (LDT original)** comme **référence technique HyMAP-3** en attente d'une régénération physiquement fondée des paramètres semi-arides avec Augusto Getirana.

---

## 3. Enseignements multi-annuels 2016–2020 et limites structurelles (H8.3, H9, H11)

1. **L'année exploratoire 2018 était exceptionnellement humide (92,5e centile MSWEP 1981–2020)**, tandis que **2017 (2,5e), 2019 (17,5e) et 2020 (12,5e)** forment une sécheresse sévère où IMERG décroche de `−10 % à −15 %` sur le domaine (`−20 % à −37 %` sur Bouregreg).
2. **Compensation d'erreurs de `SIMGM` démontrée sur 5 ans :** un biais apparemment faible sur 2016–2020 à Lalla Chafia (`+4,1 %`) masque une sous-estimation en année humide (`−17,9 %` en 2018) et une **explosion des débits en années sèches 2019–2020 (`+130,4 %`, `KGE = −0,499`, `+431 %` en JJAS)** causée par le drainage permanent de la nappe `WA`.
3. **Déficit permanent du Haut-Sebou (`−56 % à −84 %` sur 2016–2020) :** invariant d'une année à l'autre, attribuable conjointement au **déficit orographique d'IMERG vs ERA5 (`−146` à `−198 mm/an`, soit ~30–50 % du déficit)** et à **l'hydrogéologie karstique du Moyen Atlas** (sources estivales non représentées).
4. **Validation multivariable solide sur 5 ans (`OPL_noirr_2016_2020`) :** SMAP D8 9 km (`r = 0,88` LC, `0,83` SJ, `0,67` Azzaba), GRACE (`r = 0,70`, 43/60 mois, lacune préservée), et contraste ET saison humide (surestimation vs GLEAM) vs saison sèche (inversion négative vs WaPOR en 2019–2020 due à l'irrigation non modélisée et au déficit IMERG).
5. **Infrastructure H8.3 prête (dry-run validé) :** Les 3 chaînes autonomes SLURM `2005–2020` pour `R2_SIMTOP`, `R3_SCHAAKE96` et `R4_BATS` (~39 h mur en parallèle, ~45 Go) sont prêtes à être lancées pour valider le choix final sur les 5 années contrastées.

---

## 4. Sélection multicritère Pareto invariante au routeur (H10)

Sur les 3 routeurs disposant des 4 schémas complets (`H2_L0`, `H3_KINE_FP1`, `H3_KINE_HGT`), le front de Pareto est **strictement identique** :
- **`SIMGM`** est **strictement dominé** par `SIMTOP` et `BATS` (`0/6` critère gagné) mais **conservé comme référence historique DA SMAP**.
- **`SIMTOP` (`opt_run=2`)** est recommandé comme **candidat Open-Loop principal provisoire** (meilleur compromis crues/volumes/récessions/ET/SMAP, erreur volumique Bouregreg la plus faible `21,6 %`).
- **`Schaake96` (`opt_run=3`)** est recommandé comme **candidat secondaire spécialiste étiages & intermittence** (imbattu en JJAS et `Q95` sur tous les routeurs).
- **`BATS` (`opt_run=4`)** reste sur le front de Pareto (meilleurs pics, Sebou et ET), mais présente une surproduction Bouregreg sévère (`+66 %`) à risque élevé en années sèches.

---

## 5. Section H12.4 — Transition directe vers l'assimilation SMAP (prochaine étape)

1. **Ne pas inférer l'impact DA à partir de `SM1` seule :** bien que les 4 schémas présentent des corrélations `SM1` vs SMAP quasi identiques (`r = 0,837–0,845`), leurs lois de partitionnement `Qs/Qsb` et leurs états profonds diffèrent radicalement. Un même incrément d'analyse EnKF sur `SMC_L1..L4` ne produira **pas** la même réponse en débit sous `SIMGM` (amorti par une nappe `WA` profonde découplée), `SIMTOP` (propagation directe via `ZWTEQ` sur 0–2 m), `Schaake96` (drainage bridé à `SLOPE=0,10`), ou `BATS` (drainage libre direct et ruissellement en `SMCTOT^4`).
2. **Séquence recommandée avant de relancer l'EnKF SMAP :**
   - **Étape 1 (P0) :** Exécuter les chaînes H8.3 (`2005–2020`) pour `SIMTOP` et `Schaake96` (et `BATS` pour couverture complète du front de Pareto) et vérifier sur `2016–2020` la confirmation du schéma principal (`SIMTOP` vs `Schaake96`).
   - **Étape 2 (P0/P1) :** Finaliser avec Augusto Getirana la régénération des paramètres hydrauliques HyMAP-3 semi-arides (`rivhgt`, `rivman`, `rivwth`) ; d'ici là, utiliser `HyMAP-2 linres=0` pour l'évaluation hydrométrique des expériences DA et `HyMAP-3 FP1` en parallèle technique.
   - **Étape 3 (DA SMAP) :** Lancer l'assimilation SMAP en miroir sur **`SIMGM` (référence historique)** vs **`SIMTOP` (nouvelle référence Open-Loop)** (avec CDF-matching recalculé sur la climatologie 2016–2020 spécifique à `SIMTOP` — **ne jamais réutiliser la CDF de `SIMGM` sur `SIMTOP`** !).
