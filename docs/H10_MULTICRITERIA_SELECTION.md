# H10 — Sélection multicritère Pareto et fiches de profil scientifique des 4 schémas Noah-MP

**Date :** 2 décembre 2026  
**Branche Git :** `hydro-ref-hymap3`  
**Script reproductible :** `experiments/NorthMor/h10_multicriteria/scripts/h10_multicriteria_pareto.py` (Job `8478869`)  
**Règle méthodologique stricte :** **aucun score global arbitrairement pondéré** ; évaluation sur 8 dimensions de processus, dominance de Pareto stricte vérifiée séparément sur les **3 routeurs disposant des 4 schémas complets** (`H2_L0`, `H3_KINE_FP1`, `H3_KINE_HGT`), distinction explicite entre valeur numérique, `NA` et `non_reproduit`.

---

## 1. Matrice multicritère multi-routeurs (`H10_1_multicriteria_matrix_multi_router.csv`)

| Routeur | Schéma | `KGE_ann` Bouregreg | `KGE_wet` Bouregreg | Err. pic méd. `|1−ratio|` | Lag méd. (j) | Err. étiage JJAS (m³/s) | `|ΔQ95|` (m³/s) | Récess. LC (statut / `|log10 τ|`) | `|PBIAS|` Bouregreg | `KGE_ann` Sebou cœur | `|Biais ET|` GLEAM (%) | `r` SMAP D8 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`H2_L0`** | **SIMGM** | −0,041 | −0,102 | 0,798 | 0,0 | 4,026 | 1,640 | `non_reproduit` *(41,7 %)* | 40,8 % | −0,275 | 24,6 % | 0,838 |
| **`H2_L0`** | **SIMTOP** | **+0,392** | **+0,362** | 0,580 | **0,0** | 1,664 | 1,784 | `reproduit` *(**0,318**)* | **21,6 %** | +0,076 | 21,6 % | 0,841 |
| **`H2_L0`** | **Schaake96** | +0,320 | +0,288 | 0,578 | 1,0 | **0,560** | **0,862** | `reproduit` *(0,356)* | 31,8 % | −0,110 | 26,8 % | 0,837 |
| **`H2_L0`** | **BATS** | +0,307 | +0,316 | **0,473** | **0,0** | 2,434 | 1,887 | `reproduit` *(0,326)* | 37,8 % | **+0,342** | **16,3 %** | **0,845** |
| **`H3_KINE_FP1`** | **SIMGM** | −0,396 | −0,490 | 0,910 | 8,5 | 4,254 | 2,809 | `non_reproduit` *(41,7 %)* | 41,3 % | −0,258 | 24,6 % | 0,838 |
| **`H3_KINE_FP1`** | **SIMTOP** | +0,005 | −0,103 | 0,824 | 7,5 | 2,724 | 1,907 | `reproduit` *(0,455)* | **22,0 %** | +0,067 | 21,6 % | 0,841 |
| **`H3_KINE_FP1`** | **Schaake96** | +0,031 | −0,050 | 0,840 | **2,5** | **1,058** | **1,211** | `reproduit` *(**0,412**)* | 30,0 % | −0,066 | 26,8 % | 0,837 |
| **`H3_KINE_FP1`** | **BATS** | **+0,090** | **+0,070** | **0,687** | 3,0 | 3,342 | 2,874 | `reproduit` *(0,487)* | 38,2 % | **+0,342** | **16,3 %** | **0,845** |
| **`H3_KINE_HGT`** | **SIMGM** | −0,086 | −0,150 | 0,824 | **1,0** | 4,027 | 1,624 | `non_reproduit` *(41,7 %)* | 40,8 % | −0,275 | 24,6 % | 0,838 |
| **`H3_KINE_HGT`** | **SIMTOP** | +0,142 | +0,052 | 0,745 | 4,5 | 1,661 | 1,772 | `reproduit` *(**0,356**)* | **21,6 %** | +0,074 | 21,6 % | 0,841 |
| **`H3_KINE_HGT`** | **Schaake96** | +0,132 | +0,073 | 0,736 | 1,5 | **0,558** | **0,864** | `reproduit` *(0,367)* | 31,3 % | −0,108 | 26,8 % | 0,837 |
| **`H3_KINE_HGT`** | **BATS** | **+0,163** | **+0,150** | **0,593** | 2,0 | 2,432 | 1,858 | `reproduit` *(0,441)* | 37,9 % | **+0,344** | **16,3 %** | **0,845** |

---

## 2. Dominance de Pareto stricte — Invariance totale selon le routeur (`H10_2_pareto_dominance_by_router.csv`)

L'évaluation sur les 6 critères indépendants de processus (`KGE_wet Bouregreg`, `|1 − Ratio Pic|`, `|Erreur Q JJAS|`, `|log10(τ_sim/τ_obs)| LC`, `KGE_ann Sebou cœur`, `|Biais ET GLEAM|`) démontre un **résultat totalement invariant quel que soit le routeur (`H2_L0`, `H3_KINE_FP1` ou `H3_KINE_HGT`)** :

| Schéma | Optimal de Pareto ? | Dominé par | Domine | Critères gagnés (`H2_L0` / `H3_FP1` / `H3_HGT`) | Statut dans la stratégie de référence |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **SIMGM (`opt_run=1`)** | **NON** *(sur les 3 routeurs)* | `SIMTOP`, `BATS` | Aucun | `0 / 0 / 0` | **Référence historique DA SMAP conservée** *(non retenu comme meilleur schéma hydrologique)* |
| **SIMTOP (`opt_run=2`)** | **OUI** *(3/3 routeurs)* | Aucun | `SIMGM` | `2 / 0 / 1` | **Candidat Open-Loop principal provisoire** *(meilleur compromis hydrologique global)* |
| **Schaake96 (`opt_run=3`)** | **OUI** *(3/3 routeurs)* | Aucun | Aucun | `1 / 2 / 1` | **Candidat secondaire / spécialiste étiages & récessions** |
| **BATS (`opt_run=4`)** | **OUI** *(3/3 routeurs)* | Aucun | `SIMGM` | `3 / 4 / 4` | **Spécialiste crues / Sebou / ET** *(pénalisé par surproduction Bouregreg +66 %)* |

---

## 3. Fiches de profil scientifique des quatre schémas Noah-MP

### Fiche R1 — SIMGM (`opt_run = 1`) — *Référence historique DA (dominée en hydrologie)*
- **Mécanisme actif :** Seul schéma doté d'une nappe libre pronostique active (`WA`, `WT`, `ZWT`, `FFF=6,0`, `RSBMX=5,0`). Nécessite 9–11 ans de spin-up (`SPINUP_OPL` déjà complet).
- **Forces :** Référence historique complète sur 2016–2020 (`OPL_noirr_2016_2020`, `DA_cdf`, `DA_nocdf`), bonne cohérence SMAP (`r=0,88` LC) et GRACE (`r=0,70`).
- **Faiblesses structurelles démontrées :** Drainage souterrain estival chronique (`Qsb` > 97 % à LC), récessions `non_reproduit` (`41,7 %` valides), et **explosion du biais en années sèches 2019–2020** (`+130,4 %`, `KGE = −0,499` à Lalla Chafia ; `+431 %` en JJAS sur 5 ans). Strictement dominé par `SIMTOP` et `BATS`.
- **Rôle retenu :** Conservé impérativement comme **benchmark historique** pour mesurer le gain net du changement de schéma avant/après assimilation SMAP.

### Fiche R2 — SIMTOP (`opt_run = 2`) — *Candidat Open-Loop principal provisoire*
- **Mécanisme actif :** Table d'eau diagnostique `ZWTEQ` (100 sous-couches sur 6 m, `FFF=2,0`, `RSBMX=4,0`) extrayant le drainage directement des 4 couches de sol (`0–2 m`) ; `WA`/`WT` sont inactifs (fantômes).
- **Forces :** **Meilleur compromis global** : `KGE_ann` le plus élevé sur Bouregreg (`+0,392`, dont `+0,593` à Lalla Chafia sous `H2_L0`), **plus faible erreur volumique Bouregreg (`|PBIAS| = 21,6 %`)** sur les 3 routeurs, meilleure fidélité de récession (`|log10 τ| = 0,318–0,356`), compromis ET raisonnable (`+21,6 %`), très forte corrélation SMAP (`0,841`).
- **Faiblesses / Risques :** Surestime encore les débits estivaux JJAS à Bouregreg (`1,66 m³/s` d'écart absolu vs `0,56` pour Schaake96) ; performance en années sèches (`2017`, `2019–2020`) à confirmer impérativement via H8.3.
- **Pertinence pour DA SMAP :** Excellente lisibilité physique (tous les incréments EnKF sur `SMC 0–2 m` se propagent directement vers `ZWTEQ`, `Qs` et `Qsb` sans couplage à une nappe profonde `WA` déconnectée).

### Fiche R3 — Schaake96 (`opt_run = 3`) — *Spécialiste étiages, intermittence et récessions*
- **Mécanisme actif :** Infiltration de Schaake96 (`INFIL`) + drainage gravitaire de fond bridé par **`SLOPETYP=1` → `SLOPE=0,10` codé en dur** (`QDRAIN = 0,10 · WCND(4)`) ; `WA`/`WT`/`ZWT` tous fantômes.
- **Forces :** **Nettement meilleur sur les étiages JJAS (`|ΔQ| = 0,56 m³/s`, `|ΔQ95| = 0,86 m³/s`) sur les 3 routeurs**, meilleur taux de reproduction des récessions (`83,3 %` LC, `100 %` SJ sous `H3_KINE_HGT`), très bon `KGE` à Lalla Chafia (`+0,569` H2_L0, `+0,370` H3_HGT), pas de surproduction Bouregreg (`PBIAS LC = −8 %`).
- **Faiblesses / Risques :** Le blocage `SLOPE = 0,10` maintient un sol profond humide tout en sous-estimant le drainage hivernal dans le Haut-Sebou (`−77,5 %`) et en augmentant le biais ET (`+26,8 %`, le plus élevé des 4 schémas).
- **Pertinence pour DA SMAP :** Très prometteur pour les bassins semi-arides intermittents ; doit absolument être comparé à `SIMTOP` sur les années sèches `2017/2019–2020` (H8.3) et éventuellement testé avec `GENPARM_slope035.TBL` (H11.2).

### Fiche R4 — BATS (`opt_run = 4`) — *Spécialiste crues, bilan ET et Haut-Sebou*
- **Mécanisme actif :** Saturation en puissance 4 (`FSAT = SMCTOT^4`) + drainage libre direct (`QDRAIN = 1,0 · WCND(4)`, soit 10× Schaake96 à humidité égale) ; `WA`/`WT`/`ZWT` tous fantômes.
- **Forces :** Gagne le plus grand nombre de critères isolés (`3–4/6`) : plus faible atténuation des pics de crue, meilleur `KGE` sur le Haut-Sebou (`+0,342`, déficit ramené à `−43 %`), plus faible biais ET GLEAM (`+16,3 %`), meilleure corrélation SMAP (`0,845`).
- **Faiblesses / Risques majeurs :** **Surproduction volumique sévère à Lalla Chafia (`+65,4 %` à `+66,8 %`)** et drainage estival excessif (`2,43–3,34 m³/s` d'erreur JJAS, `+216 %` à Ait Khabbach) — risque élevé de sur-simulation forte en années sèches `2019–2020`.
- **Rôle retenu :** Maintenu sur le front de Pareto comme borne supérieure de production d'écoulement ; non recommandé comme référence unique tant que son comportement sur `2016–2020` (H8.3) n'est pas vérifié.

---

## 4. Note de travail — Priorités (`P0` / `P1` / `P2`)

- **P0 :** Confirmer le choix provisoire **`SIMTOP` (principal) + `Schaake96` (secondaire étiages)** sur les 5 années contrastées `2016–2020` dès la fin des chaînes H8.3 (en particulier sur les sécheresses 2017 et 2019–2020).
- **P1 :** Ré-évaluer l'assimilation SMAP comparativement sur `SIMGM` (référence historique) vs `SIMTOP` (et idéalement `Schaake96`), sans supposer que la faible différence en `SM1` implique une réponse EnKF identique.
- **P2 :** Vérifier si l'essai `GENPARM_slope035.TBL` (H11.2) déplace `Schaake96` sur le front de Pareto entre `SIMTOP` et `BATS`.
