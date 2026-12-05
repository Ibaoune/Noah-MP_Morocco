# Configuration Open-Loop de référence Noah-MP–HyMAP pour le Maroc (NorthMor)

**Statut explicite :** **`VALIDÉE POUR L'OPEN-LOOP PLURIANNUEL 2016–2020 (4 SCHÉMAS × 2 ROUTEURS HARMONISÉS, 61/61 JOBS SLURM COMPLETED) — PROVISOIRE SUR LE ROUTEUR HYMAP-3 EN ATTENTE DE RÉVISION HYDRAULIQUE SEMI-ARIDE`**  
**Date :** 5 décembre 2026 *(aligné strictement sur la sélection Pareto 32 combinaisons de `docs/H10_MULTICRITERIA_SELECTION.md`)*  
**Branche Git :** `hydro-ref-hymap3`

---

## 1. Décision de configuration fondée sur les données `2016–2020`

L'évaluation complète des quatre schémas Noah-MP sur les 5 années contrastées `2016–2020` (dont trois années sèches `2017`, `2019`, `2020` et une année exceptionnellement humide `2018`, `92,5e centile`) démontre deux résultats structurants :
1. **Aucun schéma unique ne domine simultanément tous les bassins et tous les régimes hydrologiques.**
2. **La préférence provisoire antérieure pour `SIMTOP` (issue de `2018`) n'est PAS confirmée hors `2018` :** sur l'ensemble `2016–2020`, `SIMTOP` affiche le plus faible `|PBIAS|` Bouregreg (`19,2 %`) et domine seul `SIMGM`, mais son avantage est concentré sur `2018` (`KGE = +0,589` à Lalla Chafia). **Sur les 4 années hors `2018` (`2016, 2017, 2019, 2020`), `BATS` domine strictement `SIMTOP`** sur les 4 critères hydrologiques de base sous les deux routeurs (`HyMAP-2 L0` : KGE Bouregreg `0,282` vs `0,129`, `|PBIAS|` `42,6 %` vs `43,7 %`, MAE JJAS `1,600` vs `1,800 m³/s`, KGE Haut-Sebou `0,147` vs `0,123`). Sur les **32 combinaisons** de robustesse Pareto (`2 routeurs × 4 périodes × 4 jeux de critères`), les fréquences de non-dominance sont : **`Schaake96` `32/32`**, **`BATS` `31/32`**, `SIMTOP` `22/32`, `SIMGM` `13/32`.

En conséquence directe des données `2016–2020` (sans score pondéré arbitraire), la configuration Open-Loop retenue est un **binôme complémentaire `BATS` + `Schaake96`**, accompagné de `SIMTOP` (compromis volumique 5 ans) et de `SIMGM` (référence historique DA SMAP) :

| Composante | Configuration retenue | Statut | Justification factuelle (`2016–2020`) | Défaut / réserve connue |
| :--- | :--- | :---: | :--- | :--- |
| **Modèle de surface** | **Noah-MP 4.0.1** (`LISF`, `0,05°`, `121×181`, `15 mn`, 4 couches `0,1/0,3/0,6/1,0 m`, `dveg=2`, `crop=0`, zéro irrigation) | **`VALIDÉE`** | Fermeture bilan `< 0,25 % P` (`R2–R4`), forte cohérence `SM1` vs SMAP (`r = 0,88` LC, `0,83` SJ) et ESA CCI (`r = 0,95`) | Pas de karst, pas d'irrigation ni de pertes en lit |
| **Schéma hydrologique principal** | **`R4 — BATS` (`opt_run = 4`)** | **`VALIDÉE (réf. principale)`** | Non dominé **`31/32`** ; **domine `SIMTOP` hors `2018`** ; meilleur KGE à Sidi Jabeur **`5/5` ans** (`+0,476`), Haut-Sebou (`+0,291`), années sèches agrégées Bouregreg (`+0,196`), crues `P90/P95` et ET GLEAM domaine (`+4,9 %`) | Surestime Lalla Chafia (`+66,2 %`, `+89,1 %` en années sèches) ; plus faible amplitude GRACE (`r = 0,601`, `std_ratio = 0,844`) |
| **Schéma secondaire complémentaire** | **`R3 — Schaake96` (`opt_run = 3`)** | **`VALIDÉE (réf. complémentaire étiages/sécheresses)`** | Non dominé **`32/32`** ; imbattu en étiages JJAS (`MAE = 0,920 m³/s`), récessions (`71,2 %`, $\tau_{\text{ratio}} = 1,08$ à LC), KGE 5 ans LC (`+0,515`) et stabilité sèche LC (`−17,8 %` ; `+0,6 %` en `2020`) | Sous-estime Sidi Jabeur (`−53,1 %`) et Haut-Sebou (`−76,1 %`) ; drainage profond bridé par `SLOPETYP=1 → SLOPE=0,10` |
| **Compromis volumique 5 ans** | **`R2 — SIMTOP` (`opt_run = 2`)** | **`CONSERVÉE (compromis volumique)`** | Plus faible `|PBIAS|` Bouregreg sur 5 ans (`19,2 %` : LC `+35,0 %`, SJ `−3,5 %`), meilleur `KGE_all` 5 ans (`+0,345`), seul à dominer strictement `SIMGM` sur `2016–2020` (`22/32` Pareto) | Avantage concentré sur l'année humide `2018` ; **dominé par `BATS` hors `2018`** ; surestime LC en années sèches (`+83,8 %`, `+166,5 %` en `2020`) |
| **Référence historique DA SMAP** | **`R1 — SIMGM` (`opt_run = 1`)** (`SPINUP_OPL` + `OPL_noirr_2016_2020`) | **`VALIDÉE (archive historique DA)`** | Continuité directe avec `DA_cdf_noirr_2016_2020` ; meilleur `r` GRACE (`0,687`, `std_ratio = 0,976`) | Strictement dominé par `SIMTOP` sur `2016–2020` ; drainage estival chronique (`+431 %` JJAS LC), compensation d'erreurs (`+130 %` en `2019–2020`), résidu `float32 WA` (`−1,9` à `−5,9 mm/an`) |
| **Forçages météorologiques** | **MERRA-2** + **GPM IMERG V07B Final** (`overlay`, repli MERRA-2 sur lacunes) | **`VALIDÉE (réf. commune)`** | Comparabilité stricte avec l'historique DA (`2005–2020`) | Déficit orographique vs ERA5 (`−146` à `−198 mm/an` Haut-Sebou) et décrochage `−20` à `−37 %` Bouregreg en `2019–2020` (test `P0` H11) |
| **Routeur hydrométrique comparatif** | **HyMAP-2 (`linres = 0`, `15 mn`, `coldstart 2015-01-01`, LDT original)** | **`VALIDÉE (réf. hydrométrique provisoire)`** | Préserve la dynamique de crue (`lag ≈ 0 j`), les récessions (`53,4 %` à `71,2 %` reproduites) et un stockage réaliste | En attente de régénération physiquement fondée des paramètres semi-arides de HyMAP-3 |
| **Routeur technique HyMAP-3** | **HyMAP-3 (`kinematic`, `linres = 0`, `FP1`, `coldstart 2015-01-01`, LDT original)** | **`PROVISOIRE (réf. technique)`** | Conserve le même front de Pareto 5 ans `{SIMTOP, Schaake96, BATS}` | Échec universel sur les récessions (`< 50 %` pour les 4 schémas : `27,6 %` à `47,9 %`) et chute de `ΔKGE = −0,21` à `−0,30` (`rivhgt = 0,50 m`, `rivman = 0,10416`) |

*Niveau de confiance de la sélection (`BATS` + `Schaake96`) : **moyen** — les deux schémas encadrent les volumes de Lalla Chafia par excès (`+66 %`) et par défaut (`−16 %`) ; `SIMTOP` reste pertinent si la priorité exclusive est le bilan volumique agrégé 5 ans incluant une forte crue comme `2018`.*

---

## 2. Synthèse chiffrée humide vs sec (`HyMAP-2 linres=0`, `2016–2020`)

| Configuration | `KGE` 5 ans LC / SJ | `PBIAS` 5 ans LC / SJ | `KGE` `2018` LC / SJ | `KGE` hors `2018` Bouregreg | `KGE` `17/19/20` LC / SJ | `PBIAS` `17/19/20` LC / SJ | `MAE` JJAS (m³/s) | Récess. LC / SJ (%) | `KGE` Haut-Sebou (4 st.) | Biais ET GLEAM Dom. | `r` SMAP LC / GRACE |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`BATS` (Principal, 31/32)** | `+0,201` / **`+0,476`** | `+66,2 %` / **`+0,7 %`** | `+0,176` / **`+0,466`** | **`+0,282`** | `+0,035` / **`+0,357`** | `+89,1 %` / **`+6,7 %`** | `1,600` | `50,0` / `76,5` | **`+0,291`** | **`+4,9 %`** | `0,882` / `0,601` |
| **`Schaake96` (Compl., 32/32)** | **`+0,515`** / `+0,055` | **`−15,8 %`** / `−53,1 %` | `+0,574` / `+0,077` | `+0,049` | **`+0,181`** / `−0,107` | **`−17,8 %`** / `−55,7 %` | **`0,920`** | **`70,0`** / `72,5` | `−0,131` | `+12,7 %` | `0,880` / `0,640` |
| **`SIMTOP` (Comp. vol., 22/32)** | `+0,454` / `+0,235` | `+35,0 %` / `−3,5 %` | **`+0,589`** / `+0,168` | `+0,129` | `−0,033` / `+0,145` | `+83,8 %` / `+19,0 %` | `1,800` | `56,7` / **`80,4`** | `+0,095` | `+7,1 %` | `0,881` / `0,670` |
| **`SIMGM` (Archive DA, 13/32)** | `+0,155` / `−0,051` | `+4,3 %`* / `−42,8 %` | `+0,079` / `−0,161` | `−0,009` | `−0,113` / `−0,018` | `+51,3 %` / `−22,5 %` | `2,369` | `40,0` / `66,7` | `−0,270` | `+14,4 %` | `0,880` / **`0,687`** |

*\*Compensation d'erreurs sur `SIMGM` à Lalla Chafia : `−17,9 %` en `2018` compensé par `+126,8 %` en `2019` et `+136,3 %` en `2020`.*

---

## 3. Erreurs structurelles résiduelles connues (à ne PAS masquer par calibration aveugle)

1. **Déficit permanent du Haut-Sebou (`−34,8 %` BATS à `−76,1 %` Schaake96) :** persiste sur les 4 schémas et les 5 années, y compris en été sec → attribuable conjointement au déficit orographique IMERG (`−146` à `−198 mm/an` vs ERA5) et aux **résurgences karstiques du Moyen Atlas** absentes de Noah-MP.
2. **Incapacité universelle à simuler les assecs stricts (`Q ≤ 0,10 m³/s`) :** `0 jour` simulé par tous les schémas contre `420 j` observés à Lalla Chafia et `617 j` à Sidi Jabeur (seul `Schaake96` descend régulièrement sous `0,50 m³/s` : `635 j` LC et `597 j` SJ vs `865`/`969 j` obs).
3. **Surestimation de `BATS` (`+66 %` 5 ans, `+89 %` sec) et `SIMTOP` (`+35 %` 5 ans, `+84 %` sec) à Lalla Chafia :** `Schaake96` est le seul schéma volumiquement stable à Lalla Chafia en sécheresse (`−17,8 %`).
4. **Absence d'irrigation (`crop=0`) et de régulation (`reservoir=0`) :** démontrée sur les 4 schémas par l'inversion systématique du biais ET face à WaPOR v3 en `2019–2020` (`−13,7 %` à `−20,9 %` domaine, `−30,6 %` à `−40,2 %` LC).
5. **Configurations HyMAP-3 formellement écartées :** `FP0` (piège latéral statique, H8.1), `local inertia + FP1` sur LDT original (`fslpmax = 1e-5`, H8.2) et `local inertia + FP2` (échec hydraulique `Q = 0`, erreur de masse `2,6–7,0 %`, H8.2). `HGT` et `MAN` restent des expériences de sensibilité exploratoires.

---

## 4. Paramètres techniques exacts et sorties validées

- **Template LISF Noah-MP :** `experiments/NorthMor/h8_3_multiyear_ref/templates/lis_h83_noahmp.config.template` (`121×181`, `0,05°`, `32` cœurs MPI `4×8`, `SOILPARM/GENPARM/MPTABLE.TBL` originaux intacts).
- **Productions validées (`2016–2020`, restarts annuels SHA256, `SPINUP_GATE = PASS`) :**
  - `R4_BATS` : `experiments/NorthMor/h8_3_multiyear_ref/OPL_R4_BATS_2016_2020/`
  - `R3_SCHAAKE96` : `experiments/NorthMor/h8_3_multiyear_ref/OPL_R3_SCHAAKE96_2016_2020/`
  - `R2_SIMTOP` : `experiments/NorthMor/h8_3_multiyear_ref/OPL_R2_SIMTOP_2016_2020/`
  - `R1_SIMGM` : `experiments/NorthMor/matrix_2016_2020/OPL_noirr_2016_2020/` (historique intact)
- **Routages harmonisés (`coldstart 2015-01-01`, 2015 = spin-up hydraulique) :** `experiments/NorthMor/h8_3_multiyear_ref/routing/output/h83_{HYMAP2L0,HYMAP3FP1}_{SIMGM,SIMTOP,SCHAAKE96,BATS}/`.

---

## 5. Transition directe vers l'assimilation de données SMAP (EnKF)

1. **`SM1` quasi identique ≠ réponse hydrologique identique à l'EnKF :** les 4 schémas affichent des corrélations `SM1` quasi indiscernables face à **SMAP** (`r_basin = 0,880–0,882` LC, `0,829–0,831` SJ), **ESA CCI** (`r_basin = 0,947` domaine, `0,948–0,951` LC) et **ASCAT** (`r_basin = 0,849–0,850` LC). En revanche, le **couplage vertical `r(SM1, SM4)`** varie fortement selon le schéma et l'année (`H9F_LAI_and_deep_SM_intercomparison.csv`) : en `2018` humide, `r(SM1, SM4) = 0,020` (`BATS`) et `0,024` (`SIMTOP`) contre `0,163` (`Schaake96`) et `0,261` (`SIMGM`), puis grimpe en `2017` sec à `0,519–0,706` ! Un même incrément d'analyse EnKF sur `SMC(0–2 m)` se propage donc de manière très différente :
   - **`BATS` :** réponse non linéaire rapide en surface (`SMCTOT^4`) et drainage profond direct (`QDRAIN = (1 − FCRMAX)·WCND(4)`), sans nappe amortisseuse ;
   - **`Schaake96` :** incrément redirigé vers l'infiltration de surface (`INFIL`) et le stockage profond, avec drainage `Qsb` bridé par `SLOPE = 0,10` ;
   - **`SIMTOP` :** recalcul immédiat de `ZWTEQ`, modifiant conjointement `FSAT` et `Qsb` ;
   - **`SIMGM` :** amortissement par la nappe libre découplée `WA ≈ 4 800 mm` (+ biais de drainage chronique et arrondi `float32`).
2. **Recalcul obligatoire des CDF `2016–2020` propres au schéma :** ne jamais réutiliser `noahmp_model_cdf_NorthMor.nc` (calculée sur `SIMGM`) sur `BATS`, `Schaake96` ou `SIMTOP`. Régénérer la CDF sur la grille stricte NorthMor (`16 030` points terre) avec le garde-fou `check_cdf_domain.py`.
3. **Plan expérimental DA recommandé (hors session) :** exécuter un banc d'essai DA SMAP en miroir sur **`SIMGM` (archive historique `DA_cdf_noirr_2016_2020`)** vs **`BATS` (référence principale)** et **`Schaake96` (référence étiages/sécheresses)** — avec `SIMTOP` optionnel pour test de sensibilité volumique — routés sous **`HyMAP-2 linres=0`** (puis `HyMAP-3` révisé une fois qualifié).
