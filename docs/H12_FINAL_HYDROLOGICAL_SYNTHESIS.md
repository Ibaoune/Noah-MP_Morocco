# H12 — Synthèse scientifique finale, réponses aux 12 questions et registre des hypothèses (H0–H12)

**Date :** 5 décembre 2026  
**Branche Git :** `hydro-ref-hymap3` *(zéro écriture Git ; aucune nouvelle simulation ; aucune préparation d'échange externe à ce stade)*  
**Statut global :** **`CLÔTURÉ — 61 / 61 JOBS SLURM COMPLETED (ExitCode 0:0), 3 / 3 PORTES SPIN-UP PASS, 4 SCHÉMAS × 2 ROUTEURS HARMONISÉS (2016–2020)`**

**Question scientifique centrale :**  
*Quelle paramétrisation hydrologique de Noah-MP et quelle configuration de routage HyMAP permettent de représenter au mieux les crues, les étiages et les récessions des bassins marocains, tout en préservant la cohérence du cycle hydrologique avant l'assimilation de données SMAP ?*

---

## 1. Vue d'ensemble du programme H0–H12

1. **H0–H3 :** inventaire, qualification technique `HyMAP-3` standard (`|ε| < 0,03 %`), benchmark initial routeurs et protocole multi-processus validé (`docs/H3_EVALUATION_PROTOCOL.md`).
2. **H4–H7 (+ révision ciblée 2018) :** première évaluation exploratoire sur `2018` (`92,5e centile` pluviométrique), audits code source (`WA`/`WT`/`ZWT` fantômes, `SLOPETYP=1 → SLOPE=0,10`).
3. **H8.1–H8.2 (hydraulique HyMAP-3 en milieu semi-aride) :** rejet définitif de `FP0` (piège latéral statique `×5–8 FloodStor`), démonstration que les lois allométriques globales bloquent `rivhgt = 0,50 m` et `rivman = 0,10416` sur `99,94 %` des mailles (`15 927 / 15 937`), sensibilités exploratoires `HGT` (`−60 à −73 % FloodStor`) et `MAN` (`−48 % FloodStor`), rejet de `local inertia FP2` (`Q = 0`, perte de masse `2,6–7,0 %`). Adoption de la double référence **`HyMAP-2 linres=0`** (hydrométrique provisoire) + **`HyMAP-3 kinematic FP1`** (technique comparative sur LDT original).
4. **H8.3–H10 (`2016–2020`, `61/61` jobs `COMPLETED`) :** spin-ups propres `2005–2015` (3/3 portes `PASS`), continuité vérifiée `2015→2016`, productions Open-Loop `2016–2020`, remappage conservatif `2015–2020`, 8 routages harmonisés (`coldstart 2015-01-01`), évaluation multivariable & hydrométrique complète (H9) et sélection multicritère Pareto sur 32 combinaisons (H10).

---

## 2. Réponses explicites et structurées aux 12 questions scientifiques

### Q1. `SIMGM` continue-t-il à surestimer les débits pendant les années sèches ?
- **Réponse :** **Oui, massivement à Lalla Chafia et sur les étiages des deux stations du Bouregreg** (ainsi que sur les petits bassins semi-arides `Ait Khabbach` et `Adamna`), alors qu'à Sidi Jabeur son bilan annuel reste déficitaire par sous-estimation des crues hivernales.
- **Valeurs exactes (`HyMAP-2 L0`) :** Lalla Chafia `PBIAS = +126,8 %` (`2019`, `KGE = −0,438`) et **`+136,3 %`** (`2020`, `KGE = −0,604`) ; moyenne années sèches `2017/19/20 = +51,3 %` (`KGE = −0,113`) ; été `JJAS` 5 ans : **`+431,1 %`** (`MAE = 2,683 m³/s`) à LC et **`+119,0 %`** (`MAE = 2,055 m³/s`) à SJ (`Q95exc = 1,385` vs `0,017 m³/s` obs LC). Sidi Jabeur `2017/19/20` : `PBIAS = −22,5 %` (`−63,8 %` en `2018`, `+5,5 %` en `2019`).
- **Tables / figures :** `H9H_hydrometry_metrics_10stations.csv`, `H9H_lowflows_daily.csv`, `F07`, `F08`, `F10`.
- **Limites :** dépendance à la nappe libre `WA ≈ 4 780 mm` (et artefact `float32 WA` `−4,3 à −5,9 mm/an` en `2017–2020`) et absence de pertes par transmission/évaporation en lit d'oued.
- **Niveau de confiance :** **Élevé.**

### Q2. `SIMTOP` constitue-t-il réellement un compromis robuste sur cinq ans ?
- **Réponse :** **Partiellement seulement — sur l'agrégat 5 ans oui, mais NON en dehors de l'année humide `2018`.** C'est l'une des surprises majeures de l'étude pluriannuelle : l'avantage apparent de `SIMTOP` est fortement porté par `2018` (`KGE = +0,589` à LC). En années sèches, son drainage diagnostique `ZWTEQ` (`Qsb = 12,7–19,8 mm/an`, `68–73 %` de `Qtot`) reste élevé et surestime gravement Lalla Chafia. **Hors `2018`, `BATS` domine strictement `SIMTOP`.**
- **Valeurs exactes (`HyMAP-2 L0`) :**
  - `2016–2020` complet : meilleur `|PBIAS|` Bouregreg (**`19,2 %`** : LC `+35,0 %`, SJ `−3,5 %`), meilleur `KGE_all` (`+0,345`), seul à dominer strictement `SIMGM`.
  - Années sèches `2017/19/20` : `KGE = +0,056` (vs `BATS +0,196`) ; LC `PBIAS = +83,8 %` (`2019 : +94,6 %`, **`2020 : +166,5 %`**, `KGE = −0,786`!).
  - Hors `2018` (`4 ans`) : `SIMTOP` `KGE_brg = +0,129`, `|PBIAS| = 43,7 %`, `MAE_JJAS = 1,800`, `KGE_seb = +0,123` — battu sur **les 4 critères** par `BATS` (`+0,282`, `42,6 %`, `1,600`, `+0,147`). Fréquence Pareto : `22/32` (contre `31/32` `BATS` et `32/32` `Schaake96`).
- **Tables / figures :** `H10_final_matrix_2016_2020.csv`, `H10_pareto_robustness_full_2016_2020.csv`, `H9F_water_balance_instantaneous_stocks.csv`, `F10`, `F11`.
- **Limites :** sensibilité non testée aux paramètres internes de `ZWTEQ` (`f_zwt`, `Qsb_max`) et au décrochage pluviométrique d'IMERG en `2019–2020`.
- **Niveau de confiance :** **Élevé** (constat sur les simulations IMERG-MERRA2) ; **Moyen** quant à l'extrapolation sous forçage ERA5.

### Q3. `Schaake96` conserve-t-il son avantage pour les étiages et les récessions ?
- **Réponse :** **Oui, de manière nette et robuste sur les 5 années (`32/32` non dominé sur le front de Pareto)**, même s'il reste incapable d'atteindre les assecs stricts (`Q ≤ 0,10 m³/s`).
- **Valeurs exactes (`HyMAP-2 L0`) :** `MAE_daily_JJAS` = **`0,920 m³/s`** (`0,744` LC, `1,097` SJ ; `0,764` en années sèches) contre `1,600` (`BATS`), `1,800` (`SIMTOP`) et `2,369` (`SIMGM`). `Q95exc` = **`0,172 m³/s`** LC et **`0,181 m³/s`** SJ (obs `0,017` / `0,0`). Seul schéma franchissant régulièrement `0,50 m³/s` (`635/865 j` LC, `597/969 j` SJ), mais `0 j ≤ 0,10 m³/s`. Récessions : meilleur taux de reproduction moyen (**`71,2 %`** : `70,0 %` LC avec `τ_ratio = 1,08`, `72,5 %` SJ avec `2,59`). Meilleur `KGE` 5 ans LC (**`+0,515`**, `PBIAS = −15,8 %`) et années sèches LC (`+0,181`, `−17,8 %` ; **`+0,6 %` en `2020`**).
- **Tables / figures :** `H9H_lowflows_daily.csv`, `H9H_recessions_paired_daily.csv`, `H9H_fdc_daily.csv`, `F08`, `F09`, `F10`.
- **Limites :** cet avantage découle du verrou codé en dur **`SLOPETYP=1 → SLOPE=0,10`**, qui cause en contrepartie un déficit sévère à Sidi Jabeur (`−53,1 %`) et dans le Haut-Sebou (`−76,1 %`). De plus, sous `HyMAP-3 FP1`, son taux de récessions tombe lui aussi sous `50 %` (`47,9 %`).
- **Niveau de confiance :** **Élevé.**

### Q4. `BATS` conserve-t-il ses avantages pour les crues, l'ET et le Sebou sans dégrader excessivement les années sèches ?
- **Réponse :** **Oui sur Sidi Jabeur, le Haut-Sebou, les crues `P90/P95`, l'ET GLEAM et le KGE agrégé des années sèches — MAIS NON sur les volumes de Lalla Chafia, qu'il surestime fortement.** La surprise majeure est que `BATS` gère les années sèches **mieux que `SIMTOP`** (car son `Qsb` chute plus vite en sécheresse : `5,3 mm` en `2020` vs `12,7 mm` pour `SIMTOP`).
- **Valeurs exactes (`HyMAP-2 L0`) :**
  - **Crues :** meilleur `P95` aux deux stations (`LC KGE = +0,445 / +6,0 %`, `SJ +0,190 / −51,4 %`) et meilleur sur les **20 crues majeures isolées** (`ratio pic médian = 0,578` — `0,802` à LC —, `|Err. pic| = 47,6 %`, `Err. vol. = −16,8 %`, `lag = 0,0 j`, vs `0,272` `SIMTOP`, `0,229` `Schaake96`, `0,117` `SIMGM`).
  - **ET vs GLEAM (domaine 5 ans) :** plus faible biais (**`+5,4 %`** sur cumul 5 ans / `+4,9 %` moy. des `%` annuels ; `+1,0 %` à LC).
  - **Haut-Sebou (4 st. cœur) :** meilleur **`KGE = +0,291`** (`PBIAS = −34,8 %`, `El Mers +0,789`).
  - **Sidi Jabeur :** meilleur KGE **`5 ans sur 5`** (`+0,476` 5 ans, `+0,357` années sèches, `PBIAS = +0,7 %`).
  - **Contrepartie sèche à Lalla Chafia :** `PBIAS = +66,2 %` sur 5 ans et **`+89,1 %`** en années sèches (`+136,2 %` en `2020`), `MAE_JJAS = 1,600 m³/s` (mieux que `SIMTOP 1,800`, moins bon que `Schaake96 0,920`), et plus faible corrélation GRACE (`r = 0,601`, `std_ratio = 0,844`).
- **Tables / figures :** `H9H_flood_thresholds_daily.csv`, `H9H_flood_events_2016_2020_daily.csv`, `H9F_ET_vs_GLEAM_common_support.csv`, `H9F_TWSA_vs_GRACE_common_months.csv`, `F05`, `F08`, `F10`, `F11`.
- **Limites :** surproduction chronique à Lalla Chafia (`+66 %`) et sur le petit bassin `Ait Khabbach` (`+432 %`), rendant impossible son usage seul sans `Schaake96` sur les études d'étiage.
- **Niveau de confiance :** **Élevé.**

### Q5. Les différences entre les schémas sont-elles principalement liées à `Qs`, `Qsb` ou aux stocks hydriques ?
- **Réponse :** **Conjointement à `Qs` et `Qsb` (qui contrôlent un facteur `×2` sur l'écoulement total `Qtot`), tandis que les stocks de surface `SM1` varient très peu et que `SMC_L4` ajuste en conséquence (`±0,02 m³/m³`).** Plus précisément : **`Qs` sépare `BATS` des trois autres**, tandis que **`Qsb` sépare `SIMTOP` (haut) > `SIMGM`/`BATS` (moyens) > `Schaake96` (bas)**.
- **Valeurs exactes (`2016–2020`, domaine, moyennes annuelles) :**
  - `Qs` : **`BATS 19,35 mm/an`** (`2,8×` `SIMGM 6,92` ; `SIMTOP 9,56` ; `Schaake96 8,70`) → amplitude `12,4 mm/an`.
  - `Qsb` : **`SIMTOP 18,02 mm/an`** (`2,6×` `Schaake96 6,83` ; `BATS 11,04` ; `SIMGM 10,71`) → amplitude `11,2 mm/an`.
  - `Qtot` : `Schaake96 15,53` à `BATS 30,39 mm/an` (écart `14,9 mm/an`, compensé directement par `ET` : `232,9` à `213,4 mm/an`).
  - Stocks : `SM1` quasi identique (`0,134–0,174 m³/m³`, écart `≤ 0,005`), `SMC_L4` fin `2020` : `0,1966` (`SIMTOP`) à `0,2239` (`SIMGM`, `+27 mm` sur 1 m). Seul `SIMGM` possède un stock profond `WA` actif (`ΔWA = −16,2 mm` sur 5 ans).
- **Tables / figures :** `H9F_water_balance_instantaneous_stocks.csv`, `H9F_ET_components_and_QsQsb_basins_2016_2020.csv`, `H9F_states_active_vs_ghost_jan1.csv`, `F06`.
- **Limites :** moyennes spatiales NorthMor ; localement (ex. `Lalla Chafia 2018`), `Qs` de `BATS` atteint `94,8 mm` contre `21,7 mm` pour `SIMGM`.
- **Niveau de confiance :** **Très élevé** (relations directes issues des équations Fortran et du bilan fermé à `< 0,2 %`).

### Q6. Le déficit de débit dans le Haut-Sebou persiste-t-il pour tous les schémas ?
- **Réponse :** **Oui, sans exception sur les 4 grandes stations cœur (`Azzaba`, `Ain Timedrine`, `Dar El Hamra`, `Pont de Mdez`) et sur toutes les classes climatiques**, à la seule exception du bilan global de `BATS` à `Pont de Mdez` (`+5,0 %`, obtenu par compensation entre `+30,9 %` en saison humide et `−52,2 %` en été `JJAS`!).
- **Valeurs exactes (`HyMAP-2 L0`, moy. 4 stations cœur) :**
  - `2016–2020` : `BATS −34,8 %` (`KGE +0,291`), `SIMTOP −52,1 %` (`+0,095`), `SIMGM −72,7 %` (`−0,270`), `Schaake96 −76,1 %` (`−0,131`).
  - Années sèches `2017/19/20` : `BATS −22,9 %`, `SIMTOP −40,8 %`, `SIMGM −66,4 %`, `Schaake96 −77,5 %`.
  - Été `JJAS` à `Azzaba` (`Qobs = 5,59 m³/s`) : `BATS −61,6 %`, `SIMTOP −68,7 %`, `SIMGM −71,0 %`, `Schaake96 −90,3 %`.
  - Exception locale : `Ait Khabbach` (`0,27 m³/s`, petit sous-bassin) est surestimé (`+73 %` à `+432 %`).
- **Tables / figures :** `H9H_hydrometry_metrics_10stations.csv`, `H9_1_precip_basins_2016_2020.csv`, `F07`, `F10`, `FS04`.
- **Limites :** hydrométrie mensuelle uniquement (`44/60` mois à `Pont de Mdez`), absence de pluviomètres de montagne après `2014` et absence de représentation karstique. Impossible, sans le run `P0` ERA5, de séparer expérimentalement la fraction exacte forçage (~30–50 % estimés) vs karst.
- **Niveau de confiance :** **Très élevé** (sur la persistance du déficit) ; **Moyen** (sur la partition exacte forçage vs karst).

### Q7. Le comportement de l'ET dépend-il toujours du bassin et de la saison ?
- **Réponse :** **Oui, fortement — ET il dépend aussi du produit satellitaire de référence et du régime pluviométrique annuel.**
- **Valeurs exactes :**
  - **vs `GLEAM v4.3a` (5 ans) :** sur le **domaine**, le biais positif est **hivernal/printanier (`Oct–Mai` : `+8,1 %` à `+18,4 %`)** et quasi nul en **`JJAS` (`−1,9 %` à `+5,6 %`)**. À l'inverse, à **`Azzaba` (Haut-Sebou)**, le biais positif domine en **saison sèche `JJAS` (`+17,0 %` à `+25,1 %`)** contre `+1,0 %` à `+9,6 %` en `Oct–Mai`. En `2020` (sec), le **Bouregreg** bascule en **sous-estimation hivernale** (`−29 %` à `−33 %` `Oct–Mai`).
  - **vs `WaPOR v3` (`2018–2020`) :** **inversion complète de signe** pour les 4 schémas entre `2018` humide (**`+21,7 %` à `+33,5 %`** domaine ; `+13,9 %` à `+24,6 %` LC) et `2019–2020` secs (**`−13,7 %` à `−20,9 %`** domaine ; **`−30,6 %` à `−40,2 %`** LC).
- **Tables / figures :** `H9F_ET_vs_GLEAM_common_support.csv`, `H9F_ET_vs_WaPOR_2018_2020_4schemes.csv`, `H9F_ET_components_and_QsQsb_basins_2016_2020.csv`, `F05`.
- **Limites :** `GLEAM` (`0,10°`, pilote Priestley-Taylor / MSWEP) et `WaPOR` (`0,05°`, bilan d'énergie / télédétection) divergent eux-mêmes de `> 100 mm/an` dans les zones sèches/irriguées.
- **Niveau de confiance :** **Élevé.**

### Q8. Le choix de `HyMAP-2` ou `HyMAP-3` modifie-t-il significativement le classement des schémas ?
- **Réponse :** **Il ne modifie PAS le front de Pareto 5 ans `{SIMTOP, Schaake96, BATS}`, ni le classement mensuel du Haut-Sebou, MAIS il dégrade massivement les scores journaliers du Bouregreg et modifie l'ordre des `KGE` journaliers (favorisant `BATS` par compensation d'erreur).**
- **Valeurs exactes (`2016–2020`) :**
  - Front de Pareto 5 ans : identique (`{SIMTOP, Schaake96, BATS}`, `SIMGM` dominé par `SIMTOP` seul).
  - Haut-Sebou mensuel : inchangé (`BATS +0,291/+0,294 > SIMTOP +0,095/+0,088 > Schaake96 −0,131/−0,100 > SIMGM −0,270/−0,258`).
  - Bouregreg journalier `KGE_all` : **`HyMAP-2 L0`** donne `SIMTOP (+0,345) ≈ BATS (+0,339) > Schaake96 (+0,285) > SIMGM (+0,052)` ; **`HyMAP-3 FP1`** chute de `−0,21` à `−0,30` et donne **`BATS (+0,127) > Schaake96 (+0,051) ≈ SIMTOP (+0,046) > SIMGM (−0,180)`**.
  - Récessions : `HyMAP-2 L0` `53,4 %–71,2 %` vs **`HyMAP-3 FP1` `27,6 %–47,9 %` (0/8 couples reproduits !)**.
- **Tables / figures :** `H10_final_matrix_2016_2020.csv`, `H10_final_pareto_2016_2020.csv`, `H9H_recessions_paired_daily.csv`, `F08`, `F09`, `F11`.
- **Limites :** valable pour `HyMAP-3 FP1` équipé du **LDT global original** (`rivhgt = 0,50 m`, `rivman = 0,10416`) ; ne préjuge pas d'un `HyMAP-3` doté d'une géométrie semi-aride révisée.
- **Niveau de confiance :** **Très élevé.**

### Q9. Les conclusions obtenues en `2018` restent-elles valables hors `2018` ?
- **Réponse :** **Seulement en partie — trois conclusions tiennent, mais DEUX conclusions majeures changent hors `2018`.**
  - **Ce qui tient :** (1) avantage de `Schaake96` sur les étiages et récessions ; (2) déficit permanent du Haut-Sebou sur les 4 schémas ; (3) dégradation journalière sévère sous `HyMAP-3 FP1` LDT original.
  - **Ce qui CHANGE hors `2018` (`2016, 2017, 2019, 2020`) :** (1) **la hiérarchie `SIMTOP` vs `BATS` s'inverse** : `SIMTOP` menait le Bouregreg en `2018` (`KGE LC +0,589`), mais **`BATS` domine strictement `SIMTOP` hors `2018`** (`KGE_brg +0,282` vs `+0,129`, `|PBIAS| 42,6 %` vs `43,7 %`, `MAE_JJAS 1,60` vs `1,80`, `KGE_seb +0,147` vs `+0,123`) ; (2) le biais **ET vs `WaPOR` inverse totalement son signe** (`+22/+34 %` en `2018` → `−14/−21 %` en `2019–2020`), et le biais débit de `SIMGM`/`SIMTOP` à LC explose (`+95 %` à `+166 %` en `2019–2020`).
- **Tables / figures :** `H10_pareto_robustness_full_2016_2020.csv`, `H9H_hydrometry_metrics_10stations.csv`, `H9F_ET_vs_WaPOR_2018_2020_4schemes.csv`, `F05`, `F10`.
- **Limites :** `2016–2020` ne compte que 5 années dont une seule humide (`2018`) et trois sèches (`2017, 2019, 2020`).
- **Niveau de confiance :** **Très élevé.**

### Q10. Existe-t-il des compensations d'erreurs entre production hydrologique et routage (et entre années) ?
- **Réponse :** **Oui — trois compensations d'erreurs majeures ont été quantitativement démontrées :**
  1. **Production × Routage (`BATS` × `HyMAP-3 FP1` à Lalla Chafia) :** le laminage excessif en plaine de `HyMAP-3` masque la surproduction de crue de `BATS` (`α : 1,335 → 0,943` ; `P90 PBIAS : +18,4 % → −5,9 %`), si bien que le `KGE` global de `BATS` **augmente artificiellement** (`+0,201 → +0,212`) alors que sa corrélation chute (`0,703 → 0,580`) et que ses récessions deviennent non reproduites (`43,3 %`).
  2. **Interannuelle (`SIMGM` à Lalla Chafia) :** `PBIAS = +4,3 %` sur `2016–2020` résulte de la compensation entre `−17,9 %` (`2018` humide) et `+126,8 % / +136,3 %` (`2019 / 2020` secs). Même mécanisme hors `2018`, qui maintient artificiellement `SIMGM` sur le front de Pareto (`|PBIAS| = 26,0 %`).
  3. **Saisonnière (`BATS` à `Pont de Mdez`) :** `PBIAS = +5,0 %` sur 44 mois masque `+30,9 %` en saison humide et **`−52,2 %`** en été `JJAS`.
- **Tables / figures :** `H9H_hydrometry_metrics_10stations.csv`, `H9H_flood_thresholds_daily.csv`, `H9H_recessions_paired_daily.csv`, `F08`, `F09`, `F10`, `F12`.
- **Limites :** d'autres compensations fines (p. ex. déficit IMERG vs surproduction `BATS` à Sidi Jabeur : `PBIAS = +0,7 %` malgré `−17,8 %` IMERG vs ERA5) ne pourront être quantifiées que par le run `P0` ERA5/MSWEP.
- **Niveau de confiance :** **Très élevé.**

### Q11. Quels mécanismes physiques (et numériques) sont effectivement démontrés par les résultats ?
- **Démontrés directement dans le code Fortran + sorties (certitude forte) :**
  1. Gel des états fantômes `WA`/`WT` (`R2–R4`) et `ZWT` (`R3–R4`).
  2. Verrou `SLOPETYP = 1 → SLOPE = 0,10` codé en dur limitant `QDRAIN` de `Schaake96` d'un facteur `×10` vs `BATS`.
  3. **Artefact numérique `float32` sur `WA ≈ 4 800 mm` sous `SIMGM`** (`half-ULP = 0,000244 mm/pas` → résidu `−1,88` à `−5,86 mm/an`, cumul `−21,35 mm`).
  4. Plancher `rivhgt = 0,50 m` et plafond `rivman = 0,10416` sur `99,94 %` des mailles du LDT global HyMAP-3 → débordement chronique et `< 50 %` récessions sur 5 ans.
  5. Piège latéral statique de `FP0` (`HYMAP3_calc_fldstg_lev` appelé inconditionnellement) et échec hydraulique de `local inertia FP2` (`Q = 0`, erreur masse `2,6–7,0 %`).
  6. Maintien d'un `Qsb` élevé en sécheresse sous `SIMTOP` (`ZWTEQ`) et `SIMGM` (`WA`), vs décroissance rapide sous `Schaake96` et `BATS`.
- **Fortement étayés mais restant des hypothèses à confirmer expérimentalement (certitude moyenne) :** contribution exacte du karst du Moyen Atlas dans le Haut-Sebou ; rôle exact de l'irrigation vs déficit IMERG dans l'inversion `WaPOR 2019–2020` ; pertes par transmission/évaporation en lit d'oued pour les assecs stricts (`Q = 0`).
- **Tables / figures :** `F02`, `F06`, `F12`, `FS02a/b`, `FS03a/b`.
- **Niveau de confiance :** **Très élevé** pour les 6 mécanismes démontrés ; **Moyen** pour les 3 hypothèses environnementales.

### Q12. Quelles conclusions sont importantes pour les futures expériences d'assimilation SMAP ?
- **Réponse :** quatre règles opérationnelles et scientifiques directes :
  1. **`SM1` ne permet pas de discriminer les schémas Open-Loop :** corrélations quasi identiques face à SMAP (`r = 0,880–0,882` LC, `0,829–0,831` SJ), ESA CCI (`0,947`) et ASCAT (`0,849–0,850` LC).
  2. **Le couplage vertical `r(SM1, SM4)` et la propagation des incréments EnKF diffèrent radicalement** selon le schéma et le régime climatique : en `2018` humide, `r(SM1, SM4) = 0,020` (`BATS`) et `0,024` (`SIMTOP`) contre `0,163` (`Schaake96`) et `0,261` (`SIMGM`), puis `0,519–0,706` en `2017` sec !
  3. **Ne jamais réutiliser la CDF `SIMGM` sur un autre schéma :** recalcul obligatoire des CDF `2016–2020` propres au schéma sur les `16 030` mailles terre NorthMor (avec garde-fou `check_cdf_domain.py`).
  4. **L'assimilation SMAP ne doit PAS servir à masquer des biais de routage ou de karst :** évaluer les runs EnKF en miroir sur **`SIMGM` (archive `DA_cdf_noirr_2016_2020`)** vs **`BATS` (réf. principale)** et **`Schaake96` (réf. étiages)** (et `SIMTOP` optionnel), sous **`HyMAP-2 linres=0`** tant que le LDT `HyMAP-3` semi-aride n'est pas révisé.
- **Tables / figures :** `H9F_SM1_vs_SMAP_union_AMPM_D8.csv`, `H9F_SM1_vs_ESACCI_ASCAT_2016_2020_4schemes.csv`, `H9F_LAI_and_deep_SM_intercomparison.csv`, `F05`, `F12`.
- **Limites :** impact quantitatif réel de l'EnKF sur les débits non encore testé sur `R2–R4` (hors périmètre H8–H12).
- **Niveau de confiance :** **Élevé** (sur les principes et le protocole) ; **à tester** (sur le gain hydrométrique exact de l'EnKF).

---

## 3. Registre synthétique des hypothèses testées (`H0–H12`)

| ID | Hypothèse formulée | Verdict (`2016–2020`) | Preuve principale |
| :---: | :--- | :---: | :--- |
| **HYP-1** | `2018` est représentative d'un régime normal pour choisir le schéma Noah-MP | **RÉFUTÉE** | `2018` = `92,5e centile` ; hors `2018`, `BATS` domine `SIMTOP` et le biais `WaPOR` s'inverse |
| **HYP-2** | `SIMGM` présente un biais volumique équilibré sur le Bouregreg (`+4 %` LC) | **RÉFUTÉE (compensation)** | Masque `−17,9 %` (`2018`) vs `+126,8 % / +136,3 %` (`2019 / 2020`) et `+431 %` en `JJAS` |
| **HYP-3** | Le résidu WB plus fort de `SIMGM` vient des restarts mensuels | **RÉFUTÉE** | Présent en segment annuel (`2015 : −2,65 mm`) ; cause prouvée = **arrondi `float32` sur `WA ≈ 4 800 mm`** |
| **HYP-4** | `SIMTOP` est le compromis optimal robuste sur 5 ans | **PARTIELLEMENT RÉFUTÉE** | Meilleur `|PBIAS|` 5 ans (`19,2 %`), mais `+83,8 %` LC en sec et **dominé par `BATS` hors `2018`** |
| **HYP-5** | `Schaake96` reste optimal pour étiages et récessions grâce à `SLOPE=0,10` | **CONFIRMÉE** | `MAE JJAS = 0,92 m³/s`, récess. `71,2 %`, `32/32` Pareto, mais `−53 %` SJ et `−76 %` Sebou |
| **HYP-6** | `BATS` dégrade excessivement les années sèches | **NUANCÉE / RÉFUTÉE SUR KGE** | Meilleur `KGE` sec agrégé (`+0,196`), `SJ 5/5 ans`, `31/32` Pareto, **MAIS** `+89 %` volume à LC |
| **HYP-7** | Désactiver la plaine (`FP0`) supprime le laminage dans `HyMAP-3` | **RÉFUTÉE** | Piège latéral statique (`FloodStor ×5–8`, `H8.1`), `FP0` rejeté |
| **HYP-8** | Le laminage de `HyMAP-3 FP1` provient de la géométrie LDT globale semi-aride | **CONFIRMÉE** | `rivhgt = 0,50 m` & `rivman = 0,104` sur `99,94 %` des mailles ; `< 50 %` récessions sur 4 schémas (5 ans) |
| **HYP-9** | Un changement de schéma Noah-MP suffit à corriger le déficit du Haut-Sebou | **RÉFUTÉE** | Déficit permanent `−34,8 %` (`BATS`) à `−76,1 %` (`Schaake96`) → forçage IMERG + karst |
| **HYP-10** | Des `SM1` identiques impliquent une réponse hydrologique équivalente | **RÉFUTÉE** | `r_SMAP` `0,880–0,882`, mais `Qtot` varie du simple au double (`15,5–30,4 mm/an`) et `r(SM1,SM4)` diffère fortement |

---

## 4. Points non bloquants et liste priorisée des derniers tests (`docs/H11_TARGETED_SENSITIVITY.md`)

- **`P0` :** (1) Sensibilité précipitations **`ERA5 hourly` / `MSWEP 3h`** sur `BATS` + `Schaake96` (ou `SIMTOP`, `2017–2020`, `~640 CPU-h`) ; (2) Régénération physiquement fondée du **LDT `HyMAP-3` semi-aride** + validation `Sentinel-1`/`JRC GSW` (`~16 CPU-h`).
- **`P1` :** (3) Test isolé **`Schaake96 SLOPE = 0,35`** via `GENPARM.TBL` (zéro recompilation, `~576 CPU-h`) ; (4) Sensibilité bornée aux paramètres de drainage `SIMTOP` / pédologie (`~320 CPU-h`).
- **`P2` :** (5) Mini-spin-ups jumeaux `CI sèche` vs `CI humide` (`~1 632 CPU-h`) ; (6) Qualification **`HyMAP-3 Faster`** avant ensembles EnKF (`~2 h` mur).
- **Lacunes de données documentées :** pluviomètres ABH absents après `2014` ; `MODIS_MCD15A2H` vide ; `Copernicus LAI 300 m` incomplet (`2019` absent, `3` fichiers `2020`, archives globales brutes `2,01 Go` non découpées) ; `Pont de Mdez` / `Ait Khabbach` arrêtés en août `2019` (`NA` véritable en `2020`).
