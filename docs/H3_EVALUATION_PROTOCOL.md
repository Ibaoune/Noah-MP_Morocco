# H3 — Protocole Scientifique d'Évaluation des Quatre Schémas Hydrologiques Noah-MP sous HyMAP-3 Standard

**Projet :** `NoahMP_Morocco` — Modélisation hydrologique de référence et assimilation SMAP (domaine `NorthMor`, $0{,}05^\circ \approx 5\text{ km}$)  
**Branche Git de travail :** `hydro-ref-hymap3`  
**Répertoire racine :** `/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco`  
**Répertoire principal des expériences :** `experiments/NorthMor/`  
**Statut :** Protocole H3 formalisé ; configurations et scripts SLURM HyMAP-3 prêts (non soumis) ; aucun classement définitif des schémas à ce stade.

---

## 0. Contexte Scientifique, Acquis (H0–H2) et Reprise de Session

> Ce chapitre consigne l'état exact d'avancement du projet et les décisions scientifiques verrouillées afin de permettre une reprise immédiate et sans ambiguïté dans toute nouvelle session de travail.

### 0.1 Objectif général du programme

Construire une **configuration Open-Loop hydrologique de référence** du couplage **Noah-MP 4.0.1 – HyMAP-3** adaptée aux bassins marocains (Bouregreg et Sebou, domaine `NorthMor`), avant de poursuivre l'évaluation de l'assimilation des observations satellitaires d'humidité du sol (SMAP EnKF). Il s'agit de démêler les contributions respectives :

1. des **forçages météorologiques** (MERRA-2 + GPM IMERG V07B) ;
2. des **paramétrisations hydrologiques** de surface et de subsurface de Noah-MP (`opt_run`) ;
3. du **routage fluvial** (HyMAP-2 vs HyMAP-3, réservoir linéaire, plaines d'inondation).

### 0.2 Travaux clôturés (H0–H2) — Ne pas recommencer

| Phase | Contenu réalisé et clôturé | Emplacements clés (réutilisables) |
| :--- | :--- | :--- |
| **H0 — Inventaire** | Recensement des simulations, observations, produits de validation, scripts et figures. | `docs/RUNS.md`, `docs/DATA.md`, `docs/CHANGELOG.md`, `experiments/NorthMor/opl_hydrology_sensitivity/README.md` |
| **H1 — Qualification technique HyMAP-3 standard** | Qualification de l'exécutable `src/lisf/lis/LIS`, tests numériques mensuels (janv. 2018), continuité sur restart (fév. 2018), conservation de masse, qualification du remapping 4 points $181\times 121 \to 180\times 120$ et analyse de `HYMAP_grid_area`. Décision : conserver les paramètres LDT d'Augusto Getirana (`lis_input_corrigee.d01.nc`) et le remapping actuel en documentant leurs limites. | `experiments/NorthMor/routing/plots/hymap3_jan2018/`, `hymap3_continuite/`, `hymap_remapping_h1_5/`, `experiments/NorthMor/routing/scripts/audit_hymap3_jan2018.py`, `validation_continuite_hymap3.py`, `qualification_remapping_h1_5.py` |
| **H2 — Benchmark exploratoire des routeurs (2017–2018)** | Comparaison de trois routeurs sur les mêmes flux $Q_s/Q_{sb}$ de l'OPL SIMGM historique (`OPL_noirr_2016_2020`), coldstart au 01/01/2017, mise en régime en 2017, évaluation en 2018 : **H2-L1** (HyMAP-2, `linres=1`), **H2-L0** (HyMAP-2, `linres=0`), **H3-STD** (HyMAP-3 standard, `linres=0`). **Phase clôturée.** | Sorties : `experiments/NorthMor/routing/output/benchmark_h2_{hymap2_linres1,hymap2_linres0,hymap3_standard}/`<br>Diagnostics : `experiments/NorthMor/routing/plots/benchmark_h2_2a/` et `benchmark_h2_2bc/`<br>Scripts : `audit_h2_2a_mise_en_regime.py`, `eval_h2_2bc_hydrologie.py` |

**Acquis chiffrés clés de H2 (année d'évaluation 2018, OPL SIMGM commun) :**

- **Fermeture volumique annuelle quasi exacte** sur l'ensemble du domaine pour les trois routeurs (volume entrant $V_{\text{in}} = 10\,980{,}49\text{ Mm}^3$ dont $4\,647{,}42\text{ Mm}^3$ de $Q_s$ et $6\,333{,}06\text{ Mm}^3$ de $Q_{sb}$ ; résidu relatif exact $-0{,}00045\%$ pour H2-L1, $-0{,}00021\%$ pour H2-L0, $-0{,}00117\%$ pour H3-STD).
- **Volumes annuels écoulés très proches** entre les trois routeurs ($10\,949{,}9$ / $10\,955{,}7$ / $10\,935{,}2\text{ Mm}^3$), mais **stockage en plaine d'inondation nettement plus élevé sous HyMAP-3** ($S_{\text{FLD}} = 479{,}0 \to 502{,}6\text{ Mm}^3$ vs $114{,}6 \to 121{,}6\text{ Mm}^3$ sous H2-L0).
- **Atténuation et retard des crues plus prononcés sous HyMAP-3 dans le Bouregreg** (ex. sous SIMGM à Lalla Chafia, $r_{\text{daily}}$ passe de $0{,}456$ sous H2-L0 à $0{,}084$ sous H3-STD, $\text{PBIAS} \approx -18\%$ dans les deux cas).
- **Anomalies communes aux trois routeurs** : débits estivaux excessifs dans le Bouregreg et **déficit volumique massif dans le Haut Sebou** ($\text{PBIAS}$ entre $-75{,}8\%$ à Pont de Mdez et $-86{,}2\%$ à Azzaba), démontrant que ces biais majeurs ne proviennent pas du choix du routeur seul.

### 0.3 Décisions scientifiques déjà arrêtées

1. **Routeur commun pour H3 :** HyMAP-3 standard avec `linres=0`, onde cinématique et dynamique des plaines d'inondation activée (sans présumer de sa supériorité scientifique sur HyMAP-2).
2. **Référence comparative :** HyMAP-2 (`linres=0`) est conservé pour comparaison rétrospective (les sorties HyMAP-2 des quatre schémas R1–R4 existent déjà dans `experiments/NorthMor/opl_hydrology_sensitivity/routing/`).
3. **HyMAP-3 Faster :** Installation et test reportés à la toute fin du programme.
4. **Paramètres hydrauliques LDT :** Aucune modification de `lis_input_corrigee.d01.nc` à ce stade.
5. **Priorité méthodologique (recommandation d'Augusto Getirana) :** Définir d'abord les processus hydrologiques cibles (crues, étiages, récessions, cohérence physique), puis sélectionner des métriques adaptées à ces objectifs avant toute sélection d'une configuration Open-Loop de référence.
6. **Principe d'économie et de réutilisation :** Réutiliser les simulations, scripts, tables et figures existants ; ne pas multiplier les audits techniques ni lancer de tests complémentaires non bloquants avant d'avoir évalué les quatre schémas sous HyMAP-3.

### 0.4 Question scientifique directrice de H3

> **Quelle paramétrisation hydrologique de Noah-MP (`SIMGM`, `SIMTOP`, `Schaake96`, `BATS`) permet de représenter au mieux les crues, les étiages et les récessions des bassins marocains sous HyMAP-3 standard, tout en préservant la cohérence des autres composantes du cycle hydrologique ?**

*Avertissement de portée :* Les quatre simulations Noah-MP disponibles (`R1`–`R4`, 2017–2018) ont toutes été initialisées au 01/01/2017 à partir d'un **restart SIMGM commun**. L'année 2017 joue le rôle de mise en régime exploratoire et l'année 2018 d'année d'évaluation exploratoire. La nécessité de spin-ups dédiés par schéma sera évaluée ultérieurement pour la phase de production pluriannuelle.

---

## Partie A — Formalisation des Objectifs Hydrologiques et des Métriques

### A.1 Question scientifique

Quels objectifs hydrologiques, quels découpages saisonniers/événementiels et quel jeu parcimonieux de métriques quantitatives permettent de discriminer objectivement les quatre paramétrisations Noah-MP sur les **crues**, les **étiages**, les **récessions** et la **cohérence physique**, en respectant la nature mixte du réseau hydrométrique marocain (stations journalières dans le Bouregreg et mensuelles dans le Sebou) ?

### A.2 Méthodologie

#### A.2.1 Justification climatologique des fenêtres saisonnières et des seuils (indépendamment des simulations)

Les choix de saisons et de seuils ont été vérifiés exclusivement à partir des **archives hydrométriques observées ABH nettoyées** (`data/streamflow_clean/obs_daily.csv` et `obs_monthly.csv`), sans référence aux performances des modèles.

**1. Climatologie journalière observée du Bouregreg (53 ans : 1971–2023) vs année 2018 :**

| Station ABH (bassin) | Période obs | $Q_{\text{moy}}$ (m³/s) | Part volume **Oct–Mai** | Part volume **Nov–Mai** | Part volume **Juin–Sept** | Mois d'assecs max ($Q=0$) | $P_{75}$ / $P_{90}$ / $P_{95}$ (m³/s) | $Q_{95,\text{exc}}$ ($P_5$, m³/s) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Lalla Chafia** (`b_l_chafia`, pérenne) | 1971–2023 (19 007 j) | 5,89 | **97,2 %** | 94,7 % | **2,8 %** | Août (5,8 %), Sept (4,7 %) | 2,76 / 10,20 / 24,60 | 0,015 |
| **Lalla Chafia** (`b_l_chafia`) | **2018** (364 j) | 9,74 (+65 %) | **97,5 %** | 90,9 % | **2,5 %** | 0 j (min 0,13 m³/s) | **9,81 / 25,18 / 41,65** | **0,156** |
| **Sidi Jabeur** (`b_s_jabeur`, intermittent) | 1971–2023 (18 925 j) | 5,12 | **94,7 %** | 89,6 % | **5,3 %** | Août (43,7 %), Juil (35,4 %), Sept (35,4 %), Juin (15,7 %) | 1,95 / 8,85 / 22,40 | 0,000 |
| **Sidi Jabeur** (`b_s_jabeur`) | **2018** (365 j) | 10,87 (+112 %) | **95,9 %** | 84,7 % | **4,1 %** | Juil (14 j), Août (31 j), Sept (2 j) = 47 j consécutifs | **7,34 / 27,02 / 61,70** | **0,000** |

**2. Climatologie mensuelle observée du Haut Sebou (1935–2024) vs année 2018 :**

| Station ABH (sous-bassin) | Période obs | Part volume **Oct–Mai** (climatologie) | Part volume **Oct–Mai** (2018) | Régime observé |
| :--- | :---: | :---: | :---: | :--- |
| **Aïn Timedrine** (Haut Sebou) | 1935–2024 (830 mois) | **81,4 %** | **80,9 %** | Pérenne à fort soutien karstique estival ($Q_{\text{août}} \approx 6{,}4\text{ m}^3\text{/s}$) |
| **Azzaba** (Moyen Sebou) | 1957–2024 (804 mois) | **81,4 %** | **83,4 %** | Pérenne à soutien karstique amont ($Q_{\text{août}} \approx 7{,}0\text{ m}^3\text{/s}$) |
| **Pont de Mdez** (Haut Sebou) | 1951–2019 (816 mois) | **79,1 %** | **71,4 %** | Soutien karstique + travaux/dérivation M'Dez |
| **Dar El Hamra** (Oued Zloul) | 1984–2024 (481 mois) | **93,7 %** | **96,7 %** | Montagnard pluvial naturel ($Q_{\text{juil}} \approx 0{,}26\text{ m}^3\text{/s}$) |
| **Aït Khabbach** (Guigou) | 1970–2024 (591 mois) | **85,1 %** | **86,4 %** | Tête karstique fortement pompée en été |

**Décisions justifiées sur le découpage saisonnier et les seuils :**

1. **Saison humide = Octobre–Mai (confirmée) :** Concentre **94,7 à 97,2 %** du volume écoulé climatologique dans le Bouregreg (95,9–97,5 % en 2018) et **79,1 à 93,7 %** dans le Haut Sebou. Inclure octobre est justifié : octobre représente déjà 5,0 % du volume climatologique à Sidi Jabeur et 12 jours $> P_{75}$ en 2018 (6 jours à Lalla Chafia). En 2018, 100 % des jours $> P_{75}$ à Lalla Chafia (91/91 j) et 94,5 % à Sidi Jabeur (86/91 j) tombent dans Octobre–Mai.
2. **Saison sèche = Juin–Septembre (confirmée avec ajustement diagnostique JJA) :** Concentre le cœur des bas débits et des assecs climatologiques (15,7 % à 43,7 % de jours à débit nul à Sidi Jabeur). **Ajustement méthodologique fondé sur la climatologie :** septembre peut connaître des orages convectifs précoces (ex. pic de $50{,}1\text{ m}^3\text{/s}$ le 17/09/2018 à Sidi Jabeur, 5 jours $> P_{75}$). Pour éviter qu'un épisode convectif isolé ne domine le biais volumique ou la MAE estivale, le protocole retient **Juin–Septembre** comme saison sèche principale **et** ajoute systématiquement la sous-période **Juin–Août (JJA, cœur d'étiage)** en diagnostic complémentaire.
3. **Seuil des hauts débits = $Q_{\text{obs}} > P_{75}$ (avec $P_{90}$ et $P_{95}$ en complément) :** Sur l'année d'évaluation 2018 (364–365 jours), $P_{75}$ garantit un échantillon statistiquement robuste ($N \approx 91$ jours) couvrant l'ensemble des crues significatives, tandis que $P_{90}$ ($N \approx 36$ j) et $P_{95}$ ($N \approx 18$ j) isolent les pointes extrêmes. Les seuils sont calculés **exclusivement sur la série observée 2018** de chaque station, puis le **même masque de dates** est appliqué aux quatre simulations.
4. **Conventions de dépassement (anti-ambiguïté) :**
   - $P_{75}, P_{90}, P_{95}$ désignent les **quantiles empiriques d'ordre 0,75, 0,90 et 0,95** de $Q_{\text{obs}}$ (hauts débits).
   - $Q_{95,\text{exc}}$ désigne le **débit dépassé 95 % du temps** sur la courbe des débits classés (FDC), soit mathématiquement le **5e percentile ($P_5$)** des débits (basses eaux).
5. **Définition commune des événements de crue et de récession :**
   - **Événements de crue :** Fenêtres calendaires fixées uniquement d'après les hydrogrammes observés ABH de 2018 (ex. crue majeure de mars : 05–15 mars ; crue d'avril : 22–30 avril ; crue d'octobre–novembre : 28 oct – 05 nov et 15–28 nov). Pour chaque fenêtre commune $[t_1, t_2]$, on compare le pic simulé et le pic observé à l'intérieur de la même fenêtre.
   - **Segments de récession :** Identifiés exclusivement sur $Q_{\text{obs}}$ (séquences monotones décroissantes $Q_{\text{obs}}(t+1) \le Q_{\text{obs}}(t)$ d'au moins 5 jours consécutifs avec $Q_{\text{obs}} > 0{,}1\text{ m}^3\text{/s}$ et précipitation bassinale $P < 1\text{ mm/j}$). En 2018, l'observation fournit **17 segments** à Lalla Chafia (dont la grande récession printanière-estivale de 81 jours du 22/05 au 10/08) et **13 segments** à Sidi Jabeur (dont 55 jours du 24/05 au 17/07). Les pentes simulées sont évaluées exactement sur ces mêmes dates (en excluant le premier jour après pic pour éviter la transition crue/décrue).

#### A.2.2 Définition détaillée des métriques (Prioritaires vs Complémentaires)

Notations : $Q_{\text{obs},t}$ et $Q_{\text{sim},t}$ désignent les débits observés et simulés au pas de temps $t$ sur l'échantillon commun valide $\mathcal{T}$ de taille $N$ (strictement identique entre R1, R2, R3 et R4 ; les valeurs manquantes ABH sont masquées sans jamais être converties en zéro). $\mu_o, \mu_s$ sont les moyennes, $\sigma_o, \sigma_s$ les écarts-types et $r$ le coefficient de corrélation de Pearson.

---

##### Axe 1 — Crues (Hauts débits et réponses aux événements)

1. **`KGE_wet` — Kling-Gupta Efficiency (Gupta et al., 2009) en saison humide (Oct–Mai)** *(Prioritaire)*
   - **Équation :**
     $$\text{KGE}_{\text{wet}} = 1 - \sqrt{(r - 1)^2 + (\alpha - 1)^2 + (\beta - 1)^2}, \quad \alpha = \frac{\sigma_s}{\sigma_o}, \quad \beta = \frac{\mu_s}{\mu_o}$$
     évalué sur $t \in \mathcal{T}_{\text{Oct–Mai}}$ (et décomposé systématiquement en $r, \alpha, \beta$).
   - **Interprétation physique :** Synthétise simultanément le phasage temporel des crues ($r$), la variabilité / dynamique d'amplitude ($\alpha$) et le bilan volumique saisonnier ($\beta$) sur la période qui concentre 80–97 % des écoulements.
   - **Avantages et limites :** Moins biaisé vers la sous-estimation de variance que le NSE ; sa décomposition $(r, \alpha, \beta)$ reste diagnostique. Limite : reste sensible aux erreurs sur les très grands pics et peut masquer une mauvaise performance en fin de printemps si l'hiver domine.
   - **Données nécessaires :** Débits journaliers ou mensuels ABH + débits routés HyMAP-3 (`Streamflow_tavg`, calendrier recalé $t_{\text{sim}} = t_{\text{file}} - 1\text{ j}$).
   - **Applicabilité :** Stations **journalières** (Bouregreg, $N \approx 242\text{ j}$) et **mensuelles** (Sebou, $N = 8\text{ mois}$ — interpréter avec prudence vu le faible $N$, privilégier $r$ et $\beta$).
   - **Rôle dans la sélection :** **Indicateur prioritaire** de performance globale en régime de hautes eaux.

2. **`KGE_P75` (et `KGE_P90` / `KGE_P95` en complément) — KGE conditionnel sur hauts débits observés** *(Prioritaire sur P75 ; Complémentaire sur P90/P95)*
   - **Équation :** Même formule KGE restreinte à l'ensemble des jours $\mathcal{T}_{P75} = \{t \in \mathcal{T} : Q_{\text{obs},t} > P_{75}(Q_{\text{obs}})\}$ (resp. $P_{90}$, $P_{95}$), avec décomposition $(r, \alpha, \beta)$.
   - **Interprétation physique :** Isole la capacité du schéma à transformer les pluies hivernales/printanières en ruissellement rapide ($Q_s$) et à restituer la dynamique des épisodes de crue sans contamination par les 75 % de jours de basses/moyennes eaux.
   - **Avantages et limites :** Échantillon identique et fixé par les observations ; $N \approx 91\text{ j}$ pour $P_{75}$ assure une variance stable. Limite : si un modèle produit des pics décalés de 1–2 jours hors du masque $P_{75}$, $r$ chute fortement (d'où la complémentarité avec les métriques événementielles). Pour $P_{90}$ ($N \approx 36$) et $P_{95}$ ($N \approx 18$), les corrélations sont plus bruitées.
   - **Données nécessaires :** Débits journaliers ABH et HyMAP-3.
   - **Applicabilité :** **Stations journalières uniquement** (Bouregreg). Sur stations mensuelles (Sebou), remplacé par les 3–4 mois de hautes eaux observés (`Qobs > P75_mensuel`, diagnostic complémentaire de biais volumique uniquement).
   - **Rôle dans la sélection :** **Indicateur prioritaire** (P75) pour discriminer la génération de crues ; P90/P95 en **diagnostic complémentaire** des extrêmes.

3. **Erreurs événementielles de pic ($\varepsilon_{\text{peak}}$), de volume ($\varepsilon_{\text{vol}}$) et de timing ($\Delta t_{\text{peak}}$)** *(Prioritaire sur les crues majeures observées)*
   - **Équations :** Pour chaque fenêtre de crue observée $e = [t_{1,e}, t_{2,e}]$ :
     $$\varepsilon_{\text{peak},e} = \frac{\max_{t \in e} Q_{\text{sim},t} - \max_{t \in e} Q_{\text{obs},t}}{\max_{t \in e} Q_{\text{obs},t}} \times 100\ (\%) \qquad \varepsilon_{\text{vol},e} = \frac{\sum_{t \in e} Q_{\text{sim},t} - \sum_{t \in e} Q_{\text{obs},t}}{\sum_{t \in e} Q_{\text{obs},t}} \times 100\ (\%)$$
     $$\Delta t_{\text{peak},e} = \arg\max_{t \in e} Q_{\text{sim},t} - \arg\max_{t \in e} Q_{\text{obs},t} \quad (\text{en jours, } >0 \text{ si retard simulé})$$
     Synthétisées par la médiane des erreurs absolues $|\varepsilon_{\text{peak}}|$ et $|\varepsilon_{\text{vol}}|$ et le décalage médian $\Delta t_{\text{peak}}$ sur les événements communs.
   - **Interprétation physique :** Sépare l'erreur de **production de ruissellement** ($\varepsilon_{\text{vol}}$, gouvernée par Noah-MP), l'erreur de **nervosité/étalement du pic** ($\varepsilon_{\text{peak}}$, gouvernée par le partitionnement $Q_s/Q_{sb}$ et les plaines d'inondation HyMAP-3) et l'erreur de **célérité/phasage** ($\Delta t_{\text{peak}}$, gouvernée par le routage et le forçage pluie).
   - **Avantages et limites :** Directement interprétable en hydrologie opérationnelle et insensible aux petits décalages de 1 jour contrairement à un KGE point à point. Limite : dépend du choix des fenêtres et limité aux rares crues majeures d'une seule année (3–4 événements en 2018).
   - **Données nécessaires :** Débits journaliers ABH et HyMAP-3 + pluie IMERG bassinale pour borner les fenêtres.
   - **Applicabilité :** **Stations journalières uniquement** (Bouregreg). Non applicable aux stations mensuelles du Sebou (sauf erreur de volume sur le mois de pic, ex. mars 2018, en complément).
   - **Rôle dans la sélection :** **Indicateur prioritaire** pour diagnostiquer l'équilibre production vs atténuation de crue.

---

##### Axe 2 — Étiages (Basses eaux et intermittence estivale)

4. **`MAE_dry` — Erreur absolue moyenne en saison sèche (Juin–Septembre ; et JJA en complément)** *(Prioritaire)*
   - **Équation :**
     $$\text{MAE}_{\text{dry}} = \frac{1}{N_{\text{dry}}} \sum_{t \in \mathcal{T}_{\text{dry}}} \left| Q_{\text{sim},t} - Q_{\text{obs},t} \right| \quad (\text{m}^3\text{/s})$$
   - **Interprétation physique :** Mesure directement l'amplitude moyenne (en $\text{m}^3\text{/s}$) de l'excès ou du déficit de débit en période d'étiage, gouvernée par le drainage souterrain $Q_{sb}$ estival (puisque $Q_s \approx 0$ en été).
   - **Avantages et limites :** Robuste face aux valeurs nulles ($Q_{\text{obs}} = 0$, contrairement aux erreurs relatives qui divergent) et moins dominée par un orage isolé que le RMSE. Limite : non normalisée par la taille du bassin (à rapporter à la surface ou au module lors des comparaisons inter-bassins) et ne distingue pas surestimation vs sous-estimation (d'où le couplage au biais).
   - **Données nécessaires :** Débits ABH et HyMAP-3 en Juin–Septembre (et JJA).
   - **Applicabilité :** **Stations journalières** ($N = 122\text{ j}$ en JJAS, $92\text{ j}$ en JJA) et **stations mensuelles** ($N = 4\text{ mois}$ en JJAS, $3\text{ mois}$ en JJA).
   - **Rôle dans la sélection :** **Indicateur prioritaire** de qualité des étiages (très discriminant pour l'anomalie de baseflow estival excessif).

5. **`Q95_exc` — Débit de basses eaux dépassé 95 % du temps ($P_5$ de la FDC) et écart $|\Delta Q_{95,\text{exc}}|$** *(Prioritaire)*
   - **Équation :**
     $$Q_{95,\text{exc}} = F_Q^{-1}(0{,}05), \qquad \Delta Q_{95,\text{exc}} = Q_{95,\text{exc}}^{\text{sim}} - Q_{95,\text{exc}}^{\text{obs}} \quad (\text{m}^3\text{/s})$$
     Complété par la médiane estivale $Q_{50,\text{dry}}$.
   - **Interprétation physique :** Caractérise le plancher hydrologique soutenu par le réservoir profond / la nappe en fin d'étiage, indépendamment des orages convectifs estivaux.
   - **Avantages et limites :** Totalement insensible aux crues orageuses de septembre ; directement lié au débit de base minimal. Limite : sur une série de 12 mois mensuels, le 5e percentile n'est pas bien défini (on utilise alors le minimum mensuel $Q_{\min,\text{m}}$).
   - **Données nécessaires :** Débits journaliers ABH et HyMAP-3 sur toute l'année 2018.
   - **Applicabilité :** **Stations journalières** ($Q_{95,\text{exc}}$ exact) ; sur **stations mensuelles**, remplacé par $Q_{\min,\text{m}}$ (débit minimal mensuel d'étiage) en complément.
   - **Rôle dans la sélection :** **Indicateur prioritaire** du niveau plancher d'étiage.

6. **Biais volumique en saison sèche (`VBIAS_dry` / `PBIAS_dry`)** *(Prioritaire sur bassins pérennes ; Complémentaire sur bassins intermittents)*
   - **Équations :**
     $$\Delta V_{\text{dry}} = \Delta t \sum_{t \in \mathcal{T}_{\text{dry}}} (Q_{\text{sim},t} - Q_{\text{obs},t}) \quad (\text{Mm}^3), \qquad \text{PBIAS}_{\text{dry}} = \frac{\sum_{t \in \mathcal{T}_{\text{dry}}} (Q_{\text{sim},t} - Q_{\text{obs},t})}{\sum_{t \in \mathcal{T}_{\text{dry}}} Q_{\text{obs},t}} \times 100\ (\%)$$
     (calculé sur JJAS et sur JJA).
   - **Interprétation physique :** Quantifie le surplus ou le déficit total d'eau restitué en rivière durant la saison sèche, directement comparable au cumul estival de $Q_{sb}$.
   - **Avantages et limites :** Donne le signe du biais (absent de la MAE). Limite : `PBIAS_dry` explose en pourcentage lorsque $\sum Q_{\text{obs}} \to 0$ (ex. Dar El Hamra ou Sidi Jabeur en JJA) ; privilégier alors le biais absolu $\Delta V_{\text{dry}}$ (en $\text{Mm}^3$ ou en lame d'eau $\text{mm}$) et le ratio $Q_{\text{sim}}/Q_{\text{obs}}$.
   - **Données nécessaires :** Débits ABH et HyMAP-3 (JJAS et JJA).
   - **Applicabilité :** **Stations journalières et mensuelles**.
   - **Rôle dans la sélection :** **Indicateur prioritaire** (en volume/lame d'eau) sur l'excès de drainage estival.

7. **Fréquence et durée maximale des faibles débits et des assecs (`F_low`, `D_low`, `F_zero`, `D_zero`)** *(Complémentaire / Diagnostique structurant)*
   - **Équations :** Pour des seuils fixes $q_{\text{zero}} = 0{,}01\text{ m}^3\text{/s}$ (assec pratique) et $q_{\text{low}} = 0{,}10\text{ m}^3\text{/s}$ (très bas débit, complété par le seuil relatif $Q \le 0{,}5\text{ m}^3\text{/s}$ si aucun schéma ne descend sous $0{,}10\text{ m}^3\text{/s}$) :
     $$F_{\text{thr}} = \sum_{t \in \mathcal{T}_{\text{dry}}} \mathbb{I}(Q_t \le q_{\text{thr}}) \quad (\text{jours}), \qquad D_{\text{thr}} = \max \text{longueur de séquence consécutive avec } Q_t \le q_{\text{thr}}$$
   - **Interprétation physique :** Mesure la capacité à reproduire l'intermittence des oueds semi-arides (ex. 47 jours consécutifs d'assec à Sidi Jabeur en 2018).
   - **Avantages et limites :** Très parlant physiquement. Limite : aucun schéma Noah-MP couplé à HyMAP sans pertes en rivière (*transmission losses*) ni prélèvements n'atteint $Q \le 0{,}10\text{ m}^3\text{/s}$ en 2018 (déjà observé sous HyMAP-2) ; l'indicateur devient alors binaire/saturé ($0$ vs $47$–$60$ j) et ne discrimine plus les schémas entre eux, d'où son classement en **diagnostic complémentaire** (avec seuil relatif $Q \le 1{,}0\text{ m}^3\text{/s}$ pour hiérarchiser le degré d'assèchement).
   - **Données nécessaires :** Débits journaliers ABH et HyMAP-3.
   - **Applicabilité :** **Stations journalières uniquement**.
   - **Rôle dans la sélection :** **Diagnostic complémentaire** (met en évidence une limite structurale commune plutôt qu'un critère discriminant seul).

---

##### Axe 3 — Récessions (Dynamique de tarissement)

8. **Temps caractéristique de tarissement ($\tau$) et taux de décroissance exponentiel ($\alpha$) sur fenêtres communes** *(Prioritaire)*
   - **Équations :** Sur chaque segment de récession commun $k$ (identifié sur $Q_{\text{obs}}$, durée $\ge 5$ j, sans pluie $P < 1\text{ mm/j}$, en retirant le jour de pic $t_0$ pour démarrer à $t_0+1$), on ajuste le modèle de Maillet (réservoir linéaire) par régression linéaire sur $\ln Q$ :
     $$\ln Q(t) = \ln Q(t_1) - \alpha_k (t - t_1), \qquad \tau_k = \frac{1}{\alpha_k} \quad (\text{jours})$$
     On reporte la médiane de $\tau_k$ (et l'erreur relative $\varepsilon_\tau = (\tau_{\text{sim}} - \tau_{\text{obs}})/\tau_{\text{obs}}$) en distinguant :
     - **Récession rapide post-crue** ($\tau_{\text{fast}}$, segments de 5–15 jours en hiver/printemps) ;
     - **Tarissement lent saisonnier** ($\tau_{\text{slow}}$, grande décroissance fin de printemps–été : 22/05–10/08 à Lalla Chafia, 24/05–17/07 à Sidi Jabeur).
   - **Interprétation physique :** $\tau_{\text{fast}}$ reflète la vidange du ruissellement de surface, du lit fluvial et des plaines d'inondation (couplage $Q_s$ + HyMAP-3). $\tau_{\text{slow}}$ reflète directement la constante de vidange de la zone vadose profonde ou de la nappe libre de Noah-MP ($Q_{sb}$). Un $\tau_{\text{slow}}$ simulé trop grand explique quantitativement la persistance anormale des débits estivaux.
   - **Avantages et limites :** Directement comparable entre schémas sur exactement les mêmes dates ; interprétation physique immédiate (en jours). Limite : suppose une décroissance exponentielle (linéaire) par segment ; si le débit simulé est plat ou remonte légèrement sur une fenêtre (bruit ou pluie mal phasée), l'ajustement log-linéaire a un faible $R^2$ (seuil qualité $R^2_{\text{obs}} \ge 0{,}80$ pour retenir un segment, et reporting systématique de $R^2_{\text{sim}}$).
   - **Données nécessaires :** Débits journaliers ABH et HyMAP-3 + pluie journalière IMERG.
   - **Applicabilité :** **Stations journalières uniquement** (Bouregreg). Sur les **stations mensuelles** (Sebou), un diagnostic complémentaire de **ratio de décroissance mensuelle printemps–été** ($Q_{\text{juil-août}} / Q_{\text{mar-mai}}$) remplace $\tau$.
   - **Rôle dans la sélection :** **Indicateur prioritaire** de dynamique de vidange des réservoirs de Noah-MP.

9. **Pente de récession en espace log-log de Brutsaert & Nieber ($b$ et constante $a$)** *(Complémentaire)*
   - **Équation :**
     $$-\frac{\mathrm{d}Q}{\mathrm{d}t} = a \, Q^b \iff \ln\!\left(-\frac{\Delta Q}{\Delta t}\right) = \ln a + b \ln \bar{Q}$$
     estimée sur tous les pas journaliers décroissants ($Q_{t+1} < Q_t$, $Q_t > 0{,}1\text{ m}^3\text{/s}$, hors pluie) par régression robuste (Theil-Sen ou enveloppe inférieure) sur $\bar{Q} = (Q_t + Q_{t+1})/2$.
   - **Interprétation physique :** L'exposant $b$ caractérise la non-linéarité du stockage-débit ($b = 1$ : réservoir linéaire exponentiel ; $b \approx 1{,}5$–$2$ : vidange non linéaire rapide à haut débit puis lente à bas débit ; $b > 2$ : forte hétérogénéité ou tarissement rapide en tête de bassin).
   - **Avantages et limites :** Indépendant de la date exacte de début d'un segment ; capture la non-linéarité du système. Limite : très sensible au bruit de mesure sur $\Delta Q$ à bas débit et à la discrétisation journalière.
   - **Données nécessaires :** Débits journaliers ABH et HyMAP-3.
   - **Applicabilité :** **Stations journalières uniquement**.
   - **Rôle dans la sélection :** **Diagnostic complémentaire** pour expliquer la forme non linéaire des courbes de tarissement.

---

##### Axe 4 — Cohérence physique du cycle hydrologique

10. **`PBIAS_ann` — Biais volumique annuel (et par saison)** *(Prioritaire)*
    - **Équation :**
      $$\text{PBIAS}_{\text{ann}} = \frac{\sum_{t \in \mathcal{T}_{2018}} (Q_{\text{sim},t} - Q_{\text{obs},t})}{\sum_{t \in \mathcal{T}_{2018}} Q_{\text{obs},t}} \times 100\ (\%)$$
    - **Interprétation physique :** Contrôle la partition globale $P \to ET + Q_{\text{tot}} + \Delta S$ à l'échelle du bassin versant.
    - **Avantages et limites :** Simple, universel, applicable au journalier et au mensuel. Limite : susceptible de compensation d'erreurs entre crues sous-estimées et étiages surestimés (cas typique de SIMGM à Lalla Chafia : $-18\%$ annuel masquant $-88\%$ sur les pics et $+842\%$ en été !). Ne jamais interpréter isolément.
    - **Données nécessaires :** Débits ABH et HyMAP-3 (toutes stations).
    - **Applicabilité :** **Toutes stations (journalières et mensuelles)**.
    - **Rôle dans la sélection :** **Indicateur prioritaire** de fermeture volumique globale.

11. **Évapotranspiration (`ET_bias`, `ET_RMSD`, `ET_r`) et partition $E_{\text{soil}} / T_{\text{veg}} / E_{\text{canop}}$** *(Prioritaire pour ET totale ; Complémentaire pour les composantes)*
    - **Équations :** Comparaison de `Evap_tavg` Noah-MP agrégé sur le bassin D8 (ou agrégé conservativement à la grille $0{,}10^\circ$ de GLEAM v4.3a) :
      $$\text{Biais}_{ET} = \frac{\overline{ET}_{\text{sim}} - \overline{ET}_{\text{ref}}}{\overline{ET}_{\text{ref}}} \times 100\ (\%), \quad \text{RMSD}_{ET} = \sqrt{\frac{1}{N}\sum_{t}(ET_{\text{sim},t} - ET_{\text{ref},t})^2}$$
      + fractions $f_{T} = T_{\text{veg}}/ET$, $f_{Es} = E_{\text{soil}}/ET$, $f_{Ec} = E_{\text{canop}}/ET$.
    - **Interprétation physique :** Vérifie qu'une amélioration des débits (ex. plus de ruissellement sous BATS ou SIMTOP) ne se fait pas au prix d'une dégradation irréaliste de l'ET, et identifie si la réduction d'ET provient de l'évaporation du sol nu (`ESoil`) ou de la transpiration (`TVeg`).
    - **Avantages et limites :** Contrainte indépendante forte sur le terme dominant du bilan hydrique marocain (~70–85 % de $P$). Limite : GLEAM v4.3a et WaPOR v3 sont eux-mêmes des produits satellitaires modélisés comportant des incertitudes (10–20 %), et non des mesures directes d'Eddy Covariance.
    - **Données nécessaires :** `Evap_tavg`, `ESoil_tavg`, `TVeg_tavg`, `ECanop_tavg` Noah-MP + GLEAM v4.3a ($0{,}10^\circ$, journalier) et WaPOR v3 (annuel 2018 AETI/E/T).
    - **Applicabilité :** **Tous bassins** (Bouregreg et Sebou, échelle bassin D8 et grille $0{,}10^\circ$).
    - **Rôle dans la sélection :** **Indicateur prioritaire** de cohérence du bilan d'eau/énergie ; composantes en **diagnostic explicatif**.

12. **Humidité du sol superficielle (`ubRMSD`, `R`, `R_anom` vs SMAP / ESA CCI / ASCAT) et profil profond ($\theta_1$–$\theta_4$)** *(Prioritaire pour SM surface ; Complémentaire pour profil profond)*
    - **Équations :** Sur les jours valides communs aux 4 schémas (masque QC identique) :
      $$\text{ubRMSD} = \sqrt{\frac{1}{N}\sum_{t} \left[(SM_{\text{sim},t} - \overline{SM}_{\text{sim}}) - (SM_{\text{obs},t} - \overline{SM}_{\text{obs}})\right]^2}$$
      $R = \text{corr}(SM_{\text{sim}}, SM_{\text{obs}})$, et $R_{\text{anom}}$ calculé après retrait de la moyenne mobile 31 jours.
    - **Interprétation physique :** Garantit la préservation de la dynamique hydrique de surface (essentielle pour la future assimilation SMAP !) et diagnostique le stockage/vidange dans les 4 couches ($0{,}1 / 0{,}3 / 0{,}6 / 1{,}0\text{ m}$).
    - **Avantages et limites :** `ubRMSD` et $R_{\text{anom}}$ éliminent le biais systématique lié à la différence de profondeur de mesure (~0–5 cm SMAP vs 0–10 cm Noah-MP). Limite : l'humidité de surface seule distingue souvent peu les schémas de drainage profond (déjà observé : $R \approx 0{,}88$–$0{,}91$ pour les 4 schémas), d'où l'intérêt du profil profond $\theta_3, \theta_4$ pour l'interprétation.
    - **Données nécessaires :** `SoilMoist_tavg` (couches 1–4) + SMAP SPL3SMP_E (9 km), ESA CCI v08.1 ($0{,}25^\circ$), ASCAT SWI ($0{,}10^\circ$).
    - **Applicabilité :** **Tous bassins** (échelle bassin D8 ou grille native du capteur).
    - **Rôle dans la sélection :** **Indicateur prioritaire** de non-régression (filtre de compatibilité avec la future assimilation SMAP).

13. **Partition $Q_s / Q_{sb}$, variations de stocks ($\Delta S_{\text{soil}}, \Delta S_{\text{gw}}, \Delta S_{\text{riv+fld}}$) et fermeture du bilan hydrique ($\epsilon$)** *(Complémentaire / Vérification d'intégrité)*
    - **Équations :**
      $$f_{Qs} = \frac{\sum Q_s}{\sum (Q_s + Q_{sb})}, \qquad \epsilon = P - ET - (Q_s + Q_{sb}) - (\Delta S_{\text{soil}} + \Delta S_{\text{gw}} + \Delta S_{\text{surf}})$$
      Et pour le routeur HyMAP-3 : $\epsilon_{\text{HyMAP}} = V_{\text{in}}(Q_s + Q_{sb}) - V_{\text{out}} - \Delta S_{\text{riv+fld}}$.
    - **Interprétation physique :** Contrôle la conservation stricte de la masse dans Noah-MP et HyMAP-3, explique mécaniquement le contraste entre schémas (ruissellement rapide vs recharge/drainage), et vérifie l'amplitude de la dérive de stock liée au spin-up court de 1 an (2017).
    - **Avantages et limites :** Indispensable pour détecter tout artefact numérique ou déséquilibre de stock initial ($\Delta S_{\text{soil}} + \Delta S_{\text{gw}}$ important en 2018). Limite : pas d'observation directe du partage $Q_s/Q_{sb}$ à l'échelle du bassin (les séparateurs graphiques de baseflow restent conventionnels).
    - **Données nécessaires :** Sorties journalières Noah-MP + restarts au 01/01/2018 et 01/01/2019 + sorties/restarts HyMAP-3.
    - **Applicabilité :** **Tous bassins et domaine complet**.
    - **Rôle dans la sélection :** **Vérification de cohérence et diagnostic explicatif** (seuil d'intégrité $|\epsilon|/P < 1\%$).

#### A.2.3 Tableau synthétique des objectifs, métriques et critères d'évaluation

| Axe / Objectif | Métrique | Priorité | Période / Échantillon commun | Stations journalières (Bouregreg) | Stations mensuelles (Sebou) | Cible / Critère d'interprétation |
| :--- | :--- | :---: | :--- | :---: | :---: | :--- |
| **1. Crues** | `KGE_wet` ($r, \alpha, \beta$) | **Prioritaire** | Oct–Mai 2018 | Oui ($N \approx 242$ j) | Oui ($N = 8$ m, surtout $r, \beta$) | Maximiser ($\to 1$) ; $\alpha, \beta \to 1$ |
| **1. Crues** | `KGE_P75` ($r, \alpha, \beta$) | **Prioritaire** | Jours $Q_{\text{obs}} > P_{75,\text{obs}}$ | Oui ($N \approx 91$ j) | Non (remplacé par biais mois hauts) | Maximiser ($\to 1$) sans surestimation excessive ($\beta$) |
| **1. Crues** | `KGE_P90`, `KGE_P95` | Complém. | Jours $Q_{\text{obs}} > P_{90}, P_{95}$ | Oui ($N \approx 36, 18$ j) | Non | Sensibilité aux crues extrêmes |
| **1. Crues** | $\varepsilon_{\text{peak}}$, $\varepsilon_{\text{vol}}$, $\Delta t_{\text{peak}}$ | **Prioritaire** | 3–4 fenêtres de crue obs. 2018 | Oui | Volume mois pic uniquement | $|\varepsilon_{\text{peak}}|, |\varepsilon_{\text{vol}}| \to 0\%$, $|\Delta t_{\text{peak}}| \le 1$ j |
| **2. Étiages** | `MAE_dry` (JJAS ; + JJA) | **Prioritaire** | Juin–Sept (+ Juin–Août) 2018 | Oui ($N=122$ / $92$ j) | Oui ($N=4$ / $3$ m) | Minimiser ($\to 0\text{ m}^3\text{/s}$) |
| **2. Étiages** | $Q_{95,\text{exc}}$ ($P_5$) et $\Delta Q_{95,\text{exc}}$ | **Prioritaire** | Année 2018 (FDC) | Oui | Non (remplacé par $Q_{\min,\text{m}}$) | $|\Delta Q_{95,\text{exc}}| \to 0\text{ m}^3\text{/s}$ |
| **2. Étiages** | $\Delta V_{\text{dry}}$ ($\text{Mm}^3$ / mm) & `PBIAS_dry` | **Prioritaire** | Juin–Sept (+ JJA) 2018 | Oui | Oui | Minimiser l'excès estival ($\to 0$) |
| **2. Étiages** | $F_{\text{zero}}, D_{\text{zero}}, F_{\text{low}}, D_{\text{low}}$ | Complém. | Juin–Sept 2018 | Oui | Non | Diagnostic d'intermittence (+ seuil $1\text{ m}^3\text{/s}$) |
| **3. Récessions** | $\tau_{\text{fast}}$, $\tau_{\text{slow}}$ ($\alpha = 1/\tau$) | **Prioritaire** | Segments obs. communs ($\ge 5$ j) | Oui (17 seg. LC, 13 SJ) | Non (ratio $Q_{\text{JA}}/Q_{\text{MAM}}$) | $|\varepsilon_\tau| \to 0\%$ ; $R^2_{\text{sim}}$ cohérent |
| **3. Récessions** | Exposant $b$ (Brutsaert–Nieber) | Complém. | Pas décroissants sans pluie | Oui | Non | Diagnostic de non-linéarité du tarissement |
| **4. Cohérence** | `PBIAS_ann` | **Prioritaire** | Année 2018 complète | Oui | Oui | $|\text{PBIAS}_{\text{ann}}|$ minimal (sans compensation) |
| **4. Cohérence** | `ET` vs GLEAM v4.3a / WaPOR v3 | **Prioritaire** | Année 2018 (bassin & $0{,}10^\circ$) | Oui (bassins D8) | Oui (bassins D8) | Biais réduit, RMSD bas, $r$ élevé |
| **4. Cohérence** | `SM` surface vs SMAP / ESA CCI | **Prioritaire** | Jours QC valides communs | Oui (bassins D8) | Oui (bassins D8) | Non-régression ($R \ge 0{,}85$, $\text{ubRMSD} \le 0{,}05$) |
| **4. Cohérence** | Partition $Q_s/Q_{sb}$, $\Delta S$, $\epsilon$, LAI | Complém. | 2018 + restarts | Oui | Oui | Intégrité $|\epsilon|/P < 1\%$, cohérence physique |

### A.3 Résultats disponibles

- Les séries d'observations nettoyées multi-décennales et 2018 sont disponibles et qualifiées dans `data/streamflow_clean/obs_daily.csv` (110 989 lignes, 6 stations Bouregreg) et `obs_monthly.csv` (7 367 lignes, stations Sebou).
- L'inventaire qualifié des 20 stations ABH pour 2018 existe déjà dans `experiments/NorthMor/opl_hydrology_sensitivity/postproc/tables/station_inventory_2018.csv` :
  - **7 stations principales (Qualité A/B) :** 2 journalières dans le Bouregreg (`b_l_chafia`, `b_s_jabeur`) et 5 mensuelles dans le Sebou (`ain_timedrine`, `azzaba`, `pont_de_mdez`, `dar_el_hamra`, `ait_khabbach` — cette dernière devant être interprétée avec prudence en raison du pompage agricole et du karst du Guigou).
  - **3 stations retenues avec réserves (Qualité C) :** `b_a_loudah` et `b_s_cherif` (séries ABH 2018 dupliquées à 96,3 %, $r=1{,}000$, non indépendantes) et `pont_ait_aissa` (205 km², écart d'aire +23,5 % à $0{,}05^\circ$).
  - **10 stations exclues** (coordonnées manquantes ou pas de données en 2018).
- Les métriques de base sous **HyMAP-2** (`linres=0`) pour R1–R4 sont déjà calculées (`table_multistation_metrics_2018.csv`, `table_multistation_lowflows_2018.csv`, `table_multistation_floods_2018.csv`), mais **aucune métrique de récession ($\tau$, $b$) ni de `KGE_wet` / `KGE_P75` / `Q95_exc` n'a encore été calculée sous HyMAP-3**.

### A.4 Figures et tableaux utiles

- **Existants à réutiliser comme références comparatives :**
  - `experiments/NorthMor/opl_hydrology_sensitivity/postproc/tables/station_inventory_2018.csv` (classification officielle des stations).
  - `experiments/NorthMor/routing/plots/benchmark_h2_2bc/tables/table_h2_2bc_synthese_metriques_stations.csv` (référence H2-L1 / H2-L0 / H3-STD pour SIMGM).
- **À produire à l'étape H3-Évaluation (après exécution des routages HyMAP-3) :**
  - Table unifiée des métriques prioritaires et complémentaires des 4 schémas sous HyMAP-3 (et delta par rapport à HyMAP-2).
  - Courbes des débits classés (FDC) log-échelle + courbes de récession normalisées sur les segments communs de 2018.

### A.5 Interprétation physique

Le contraste observé entre les bassins du **Bouregreg** (95–97 % du volume en Oct–Mai, forte intermittence sur l'oued Grou) et le **Haut Sebou** (79–85 % en Oct–Mai hors Zloul, étiages soutenus par des sources karstiques du Moyen Atlas) montre qu'un indicateur annuel unique (NSE ou KGE annuel) mélange des régimes dominés par des processus opposés. La séparation en quatre axes permet d'isoler : (i) l'activation du ruissellement rapide $Q_s$ en crue, (ii) la persistance du drainage profond $Q_{sb}$ en été, (iii) la constante de temps de vidange des réservoirs en récession, et (iv) la cohérence énergétique et hydrique (ET, SM, bilan).

### A.6 Note de travail (Hypothèses, limites et tests ultérieurs)

- **Année 2018 hydrologiquement humide :** En 2018, le module observé dépasse la normale 1971–2023 de $+65\%$ à Lalla Chafia et $+112\%$ à Sidi Jabeur. Les seuils $P_{75}/P_{90}/P_{95}$ de 2018 sont donc plus élevés que les seuils climatologiques. **Test ultérieur :** étendre le protocole sur la période pluriannuelle 2016–2020 (incluant années sèches 2016/2019–2020 et humide 2018) une fois le(s) schéma(s) candidat(s) retenu(s).
- **Sensibilité des récessions à la fenêtre :** Vérifier ultérieurement la sensibilité de $\tau$ à la longueur minimale de segment (5 j vs 7 j) et au seuil de pluie sans apport ($1\text{ mm/j}$ vs $0{,}5\text{ mm/j}$).
- **Limitation structurale sur les assecs :** HyMAP-3 (sans option de pertes en rivière / prélèvements) ne modélise pas les pertes par infiltration dans le lit alluvial ; les indicateurs d'assec absolu ($Q = 0$) doivent donc être interprétés comme un diagnostic de limite structurale du système couplé.

---

## Partie B — Préparation de l'Intercomparaison des Quatre Schémas sous HyMAP-3 Standard

### B.1 Question scientifique

Les quatre simulations Noah-MP existantes (`OL_R1_SIMGM`, `OL_R2_SIMTOP`, `OL_R3_SCHAAKE96`, `OL_R4_BATS`) sont-elles strictement comparables sur le plan expérimental, le benchmark H3-STD peut-il être réutilisé sans biais pour `R1 (SIMGM)`, et quelles configurations/scripts SLURM sont nécessaires pour router les expériences restantes avec HyMAP-3 standard dans des conditions rigoureusement identiques ?

### B.2 Méthodologie et vérifications techniques effectuées

#### B.2.1 Vérification des quatre simulations Noah-MP existantes (`R1`–`R4`)

Un contrôle direct des fichiers de configuration (`generated/configs/*2017-01.config`), des sommes de contrôle MD5 des restarts initiaux et des fichiers NetCDF produits confirme une **comparabilité expérimentale stricte** entre les quatre expériences :

- **Paramétrisation physique commune (hors `opt_run`) :** Noah-MP 4.0.1, pas de temps `15mn`, sortie journalière `1da`, végétation dynamique `dveg=2`, résistance stomatique Ball-Berry `crs=1`, facteur humidité sol `btr=1`, traînée de surface M-O `sfc=1`, résistance de surface `rsf=1` (Sakaguchi & Zeng), domaine `data/lis_input/lis_input_NorthMor_5km.nc` ($181 \times 121$ à $0{,}05^\circ$).
- **Seule différence physique :** `Noah-MP.4.0.1 runoff and groundwater option` = `1` (SIMGM), `2` (SIMTOP), `3` (Schaake96), `4` (BATS).
- **Forçages météorologiques strictement communs :** 2 sources (`"MERRA2"` + `"GPM IMERG"` V07B Final Run), correction topographique `"lapse-rate"` / `"none"`, interpolation bilinéaire/linéaire, aucune perturbation (`Forcing perturbation algorithm: "none"`).
- **Condition initiale strictement commune au 01/01/2017 00:00 :** Les cinq fichiers `LIS_RST_NOAHMP401_201701010000.d01.nc` (`OPL_noirr_2016_2020`, `OL_R1_SIMGM`, `OL_R2_SIMTOP`, `OL_R3_SCHAAKE96`, `OL_R4_BATS`) partagent exactement la même empreinte MD5 : `bb5313eb35214c2b4b4ff22ab6113937`.
- **Périodes et flux disponibles pour le routage :** Chaque expérience dispose de **731 fichiers journaliers** Noah-MP bruts (`LIS_HIST_201701020000.d01.nc` à `LIS_HIST_201901020000.d01.nc`) **et** de **731 fichiers remappés conservativement sur la grille HyMAP $180 \times 120$** dans `experiments/NorthMor/opl_hydrology_sensitivity/routing/runs/remap_180x120/OL_R*/SURFACEMODEL/`.

#### B.2.2 Vérification de l'identité `OL_R1_SIMGM` vs `H3-STD` (Condition de réutilisation)

Pour décider si le benchmark H2 **`H3-STD`** (`experiments/NorthMor/routing/output/benchmark_h2_hymap3_standard/`) peut être réutilisé directement comme référence `R1 (SIMGM)` dans H3, trois contrôles bloquants ont été réalisés :

1. **Identité numérique des flux $Q_s$ et $Q_{sb}$ remappés :** Comparaison pixel par pixel sur les **731 fichiers communs** (`201701020000` à `201901020000`) entre `experiments/NorthMor/opl_hydrology_sensitivity/routing/runs/remap_180x120/OL_R1_SIMGM/` et `experiments/NorthMor/routing/runoff_remap_180x120/OPL_noirr_2016_2020/` :
   - Fichiers présentant un écart sur `Qs_tavg` : **0 / 731** ($\max |\Delta Q_s| = 0{,}000\times 10^{0}\text{ kg m}^{-2}\text{ s}^{-1}$).
   - Fichiers présentant un écart sur `Qsb_tavg` : **0 / 731** ($\max |\Delta Q_{sb}| = 0{,}000\times 10^{0}\text{ kg m}^{-2}\text{ s}^{-1}$).
2. **Fenêtre exacte des lectures de ruissellement par HyMAP-3 :** L'inspection du journal `experiments/NorthMor/routing/logs/lislog_benchmark_h2_hymap3_standard.0000` confirme que HyMAP-3 (démarré au `2017-01-01 00:00` jusqu'au `2019-01-01 00:00`) lit comme **premier fichier** `LIS_HIST_201701020000.d01.nc` (et ne lit pas `201701010000`) et comme **dernier fichier** `LIS_HIST_201901020000.d01.nc` — soit exactement les 731 fichiers disponibles dans `remap_180x120/OL_R{1..4}_*`.
3. **Identité stricte de la configuration HyMAP-3 :** Le fichier `lis_hymap3_opl_benchmark_h2_standard.config` satisfait à 100 % le protocole H3 (exécutable `./src/lisf/lis/LIS`, `HYMAP3 router`, `kinematic`, `linear reservoir flag: 0`, `floodplain dynamics: 1`, `time step: 15mn`, `4x4 = 16` MPI, `lis_input_corrigee.d01.nc`, `coldstart` au `01/01/2017`, `MODEL_OUTPUT_LIST_routing.TBL`).

**Conclusion vérifiée :** **`H3-STD` est strictement identique (bit à bit en entrée et paramètres) à ce que produirait `H3-R1-SIMGM`. Il est donc réutilisé directement pour R1, et seuls 3 nouveaux runs HyMAP-3 (`R2`, `R3`, `R4`) doivent être lancés après validation de H3.**

#### B.2.3 Protocole de routage commun HyMAP-3 standard et correction de sécurité effectuée

Tous les runs HyMAP-3 de H3 partagent rigoureusement :

- **Exécutable :** `./src/lisf/lis/LIS` (environnement `arch/arch_toubkal.env`, `OMP_NUM_THREADS=1`).
- **Parallélisme & ressources SLURM :** 1 nœud, 16 tâches MPI (`4 × 4`), `--time=01:00:00` (temps mesuré sur `H3-STD`, job `8460503` : **11 min 45 s**, pic RAM 187 Mo, code retour `0`).
- **Paramètres HyMAP-3 :** `HYMAP3 routing method: kinematic`, `linear reservoir flag: 0`, `floodplain dynamics: 1`, `time step: 15mn`, `output interval: 1da`, `restart interval: 1mo`, `evaporation option: none`, `dwi flag: 0`, `2-way coupling: 0`.
- **Domaine et paramètres LDT :** `experiments/NorthMor/routing/ldt_hymap/lis_input_corrigee.d01.nc` ($180 \times 120$ à $0{,}05^\circ$).
- **Période :** `coldstart` au `2017-01-01 00:00`, fin au `2019-01-01 00:00` (2017 = mise en régime, 2018 = évaluation exploratoire).
- **Sorties :** `experiments/NorthMor/routing/tables/MODEL_OUTPUT_LIST_routing.TBL` (`Streamflow`, `RiverStor`, `RiverDepth`, `RiverVelocity`, `FloodQ`, `FloodStor`, `FloodDepth`, `FloodedFrac`, `FloodedArea`, `RunoffStor`, `BaseflowStor`).

*Audit et correction effectuée sur les fichiers préparatoires existants :* Les configurations et scripts pré-rédigés (`lis_hymap3_noahmp_r*.config`, `run_hymap3_noahmp_r*.sh`) ont été vérifiés par `diff` contre `lis_hymap3_opl_benchmark_h2_standard.config` :
- **Anomalie bloquante corrigée sur `lis_hymap3_noahmp_r1_simgm.config` :** La ligne 44 pointait précédemment vers `"experiments/NorthMor/routing/output/benchmark_h2_hymap3_standard"`, créant un risque d'écrasement du benchmark H2 en cas d'exécution accidentelle. Elle a été redirigée vers `"experiments/NorthMor/routing/output/hymap3_noahmp_r1_simgm"` avec avertissement explicite de ne pas soumettre par défaut puisque `H3-STD` est réutilisé.
- **Nettoyage des bannières de log** dans `run_hymap3_noahmp_r{1..4}_*.sh` (`Benchmark H2.1` $\to$ `H3`).
- Les `diff` confirment que `r2_simtop`, `r3_schaake96` et `r4_bats` ne diffèrent de `H3-STD` que par les 3 chemins (`Output directory`, `Diagnostic output file`, `LIS runoff output directory`). **Aucun job n'a été soumis.**

### B.3 Résultats disponibles — Matrice des quatre expériences Noah-MP à router avec HyMAP-3

| Code H3 | Expérience Noah-MP | Option `opt_run` | Entrée $Q_s/Q_{sb}$ remappée ($180\times 120$, 731 j) | Config HyMAP-3 | Script SLURM | Répertoire de sortie HyMAP-3 | Statut H3 |
| :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **H3-R1** *(réutilise H3-STD)* | `OL_R1_SIMGM` (identique bit à bit à `OPL_noirr_2016_2020`) | `1` (SIMGM) | `experiments/NorthMor/routing/runoff_remap_180x120/OPL_noirr_2016_2020` *(identique à `remap_180x120/OL_R1_SIMGM`)* | `experiments/NorthMor/routing/configs/lis_hymap3_opl_benchmark_h2_standard.config` *(contrôle optionnel : `lis_hymap3_noahmp_r1_simgm.config`)* | *(Déjà exécuté — job `8460503`, 11 min 45 s)* | `experiments/NorthMor/routing/output/benchmark_h2_hymap3_standard` | **Disponible (réutilisé)** |
| **H3-R2** | `OL_R2_SIMTOP` | `2` (SIMTOP) | `experiments/NorthMor/opl_hydrology_sensitivity/routing/runs/remap_180x120/OL_R2_SIMTOP` | `experiments/NorthMor/routing/configs/lis_hymap3_noahmp_r2_simtop.config` | `experiments/NorthMor/routing/jobs/run_hymap3_noahmp_r2_simtop.sh` | `experiments/NorthMor/routing/output/hymap3_noahmp_r2_simtop` | **Prêt — non soumis** |
| **H3-R3** | `OL_R3_SCHAAKE96` | `3` (Schaake96) | `experiments/NorthMor/opl_hydrology_sensitivity/routing/runs/remap_180x120/OL_R3_SCHAAKE96` | `experiments/NorthMor/routing/configs/lis_hymap3_noahmp_r3_schaake96.config` | `experiments/NorthMor/routing/jobs/run_hymap3_noahmp_r3_schaake96.sh` | `experiments/NorthMor/routing/output/hymap3_noahmp_r3_schaake96` | **Prêt — non soumis** |
| **H3-R4** | `OL_R4_BATS` | `4` (BATS) | `experiments/NorthMor/opl_hydrology_sensitivity/routing/runs/remap_180x120/OL_R4_BATS` | `experiments/NorthMor/routing/configs/lis_hymap3_noahmp_r4_bats.config` | `experiments/NorthMor/routing/jobs/run_hymap3_noahmp_r4_bats.sh` | `experiments/NorthMor/routing/output/hymap3_noahmp_r4_bats` | **Prêt — non soumis** |

**Commandes SLURM préparées (à n'exécuter qu'après validation explicite de H3) :**

```bash
sbatch experiments/NorthMor/routing/jobs/run_hymap3_noahmp_r2_simtop.sh
sbatch experiments/NorthMor/routing/jobs/run_hymap3_noahmp_r3_schaake96.sh
sbatch experiments/NorthMor/routing/jobs/run_hymap3_noahmp_r4_bats.sh
```

### B.4 Figures et tableaux utiles

- **Réutilisables directement :**
  - `experiments/NorthMor/routing/plots/benchmark_h2_2a/figures/f1_monthly_storage_compartments_h2.png` et `f2_total_storage_and_monthly_variations_h2.png` (dynamique de mise en régime HyMAP-3 pour SIMGM).
  - `experiments/NorthMor/routing/plots/benchmark_h2_2bc/tables/table_h2_2bc_bilan_volumique_annuel_2018.csv` (référence de fermeture volumique HyMAP-3).
- **À générer après les 3 runs HyMAP-3 :**
  - Contrôle rapide de mise en régime et de fermeture volumique HyMAP-3 des 4 schémas (en réutilisant la logique de `audit_h2_2a_mise_en_regime.py` et `eval_h2_2bc_hydrologie.py`).

### B.5 Interprétation physique

Sous HyMAP-2 (`linres=0`), les écarts entre R1–R4 étaient directement proportionnels à la génération de $Q_s$ et $Q_{sb}$ par Noah-MP. Sous **HyMAP-3 standard**, la dynamique des plaines d'inondation mobilise un volume de stockage nettement supérieur (~480–500 Mm³ vs ~115–122 Mm³ sous H2-L0 pour SIMGM). Il est donc physiquement attendu que :
- les pics de crue intenses générés par **BATS** (et dans une moindre mesure **SIMTOP**) subissent sous HyMAP-3 un écrêtement et un laminage en plaine d'inondation plus marqués que sous HyMAP-2 — ce qui pourrait réduire la surestimation de pointe de BATS à Lalla Chafia tout en modifiant le timing ($\Delta t_{\text{peak}}$) et les récessions post-crue ($\tau_{\text{fast}}$) ;
- les contrastes d'étiage gouvernés par $Q_{sb}$ restent essentiellement pilotés par Noah-MP, mais avec un possible soutien additionnel lié à la restitution lente des plaines d'inondation.

### B.6 Note de travail (Hypothèses, limites et tests ultérieurs)

- **Spin-up Noah-MP commun (SIMGM) :** Les 4 schémas héritent au 01/01/2017 d'un profil d'humidité profonde et d'une nappe équilibrés sous SIMGM. Le réajustement de stock en 2018 reste significatif ($\Delta S_{\text{soil}} = +41{,}8$ à $+56{,}0\text{ mm}$ dans le Bouregreg, et $\Delta S_{\text{gw}} = +20$ à $+31\text{ mm}$ pour SIMGM — en partie lié aussi au caractère humide de 2018). **Test ultérieur :** spin-up dédié de plusieurs années pour les schémas retenus avant la production 2016–2020.
- **Coldstart HyMAP-3 de 1 an (2017) :** Suffisant pour le lit mineur, mais la stabilisation complète du compartiment `FloodStor` sur certaines mailles plates peut dépasser 1 an (observé en H2-2a). À surveiller via le bilan volumique $\Delta S_{\text{FLD}}$ de 2018 pour R2–R4.
- **Comparaison croisée HyMAP-3 vs HyMAP-2 :** Grâce aux sorties HyMAP-2 déjà existantes dans `opl_hydrology_sensitivity/routing/outputs/`, on pourra quantifier sans calcul supplémentaire l'interaction non linéaire `schéma Noah-MP × routeur`.

---

## Partie C — Préparation de l'Évaluation Multivariable et Recensement des Références

### C.1 Question scientifique

Dans quelle mesure les différences de débit simulé entre `SIMGM`, `SIMTOP`, `Schaake96` et `BATS` s'expliquent-elles par la redistribution interne du bilan hydrique (ET et ses composantes, humidité du sol superficielle et profonde, partition $Q_s/Q_{sb}$, végétation/LAI, stocks d'eau), et quelles observations indépendantes disponibles permettent de contraindre cette cohérence physique sans biais d'échelle spatiale ?

### C.2 Méthodologie

#### C.2.1 Règle impérative de comparaison spatiale

> **Ne jamais interpoler artificiellement une référence spatialement plus grossière vers la grille fine Noah-MP ($0{,}05^\circ$) pour évaluer les performances.**

Trois protocoles de mise en correspondance spatiale rigoureux sont appliqués selon la résolution native $\Delta x_{\text{ref}}$ du produit de référence :

1. **Référence plus grossière que Noah-MP ($\Delta x_{\text{ref}} > 0{,}05^\circ$ : GLEAM $0{,}10^\circ$, SMAP $9\text{ km}$, ASCAT $0{,}10^\circ$, ESA CCI $0{,}25^\circ$, FLUXSAT $0{,}25^\circ$) :**
   - *À l'échelle spatiale (cartes/métriques pixel) :* **agrégation conservative (moyenne pondérée par aire)** de Noah-MP ($0{,}05^\circ$) vers la grille native de la référence.
   - *À l'échelle bassin versant (séries temporelles) :* moyenne spatiale indépendante des mailles Noah-MP et des mailles natives de référence contenues dans le polygone/masque D8 du bassin, **uniquement lorsque la surface du bassin est suffisamment grande devant la maille native** (ex. Lalla Chafia 3 333 km², Sidi Jabeur 3 131 km², Aïn Timedrine 4 438 km² : ~30–45 pixels à $0{,}10^\circ$ et ~4–7 pixels à $0{,}25^\circ$ ; déconseillé à l'échelle pixel sur Dar El Hamra 655 km² pour les produits à $0{,}25^\circ$).
2. **Référence très grossière ($\Delta x_{\text{ref}} \ge 0{,}5^\circ$ / résolution effective $\sim 300\text{ km}$ : GRACE Mascons RL06.3M) :**
   - **Interdiction d'évaluation à l'échelle d'un sous-bassin individuel** (655–4 438 km² $\ll$ empreinte GRACE $\sim 90\,000\text{ km}^2$). Utilisation strictement limitée à l'échelle **régionale du domaine `NorthMor`** (ou agrégat Sebou + Bouregreg + Nord Maroc) en anomalies mensuelles de TWS.
3. **Référence plus fine que Noah-MP ($\Delta x_{\text{ref}} < 0{,}05^\circ$ : WaPOR v3 300 m, MODIS 500 m, Copernicus LAI 300 m) :**
   - Agrégation spatiale conservative (moyenne) des pixels haute résolution vers la grille Noah-MP ($0{,}05^\circ$) ou vers les masques de bassins D8, avec filtrage qualité strict avant agrégation.

#### C.2.2 Recensement vérifié sur disque des jeux de données de référence

| Composante | Référence | Disponibilité locale (vérifiée) | Résolution native & fréquence | Couverture 2017–2018 | Pertinence H3 & règle spatiale |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **Débits fluviaux** | **ABH** (`data/streamflow_clean/obs_daily.csv`, `obs_monthly.csv`) | **Disponible et nettoyé** | Ponctuel (7 stations principales + 3 réserves), J (Bouregreg) / M (Sebou) | **Complète** (2018 : 364–365 j ; 12/12 m) | **Référence centrale** (appariement D8 validé). |
| **Précipitations** | **IMERG V07B** (`data/forcing/IMERG/`) & **MERRA-2** (`data/forcing/MERRA2/`) | **Disponible** (forçage commun) | $0{,}10^\circ$ / 30 mn (IMERG) ; $0{,}5^\circ\times 0{,}625^\circ$ / 1 h (MERRA-2) | **Complète** | Identique pour R1–R4 (contrôle de forçage). |
| **Précipitations (intercomp.)** | **MSWEP v2.8 & ERA5-Land** | **Séries pré-extraites uniquement** (`experiments/NorthMor/routing/plots/sebou_bouregreg/tables/daily_precip_comparison_2018.csv` et `summary_precip_comparison_2018.csv`) ; grilles brutes absentes dans `data/validation/` | Bassinal journalier (3 bassins : Lalla Chafia, Sidi Jabeur, Dar El Hamra) | **2018 complète** (3 bassins) | **Suffisant pour H3** (réutiliser les tables/figure F2 existantes ; ne pas re-télécharger maintenant). |
| **Évapotranspiration** | **GLEAM v4.3a** (`data/validation/evapotranspiration/GLEAM/raw/E_*_GLEAM_v4.3a.nc`, `Ep_*`) | **Disponible et valide** *(note : `E_2018_GLEAM_v3.7a.nc` = fichier stub de 44 o illisible, ne pas utiliser)* | **$0{,}10^\circ$**, journalier (`E`, `Ep`) | **Complète** (2015–2020) | **Référence ET prioritaire** (agréger Noah-MP $0{,}05^\circ \to 0{,}10^\circ$ ou par bassin D8). |
| **Évapotranspiration & composantes** | **WaPOR v3** (`data/validation/evapotranspiration/WaPOR/WaPOR_v3_{AETI,E,T,NPP}/`) | **Disponible (annuel 2018–2020)** ; WaPOR v2 limité à 2016 | GeoTIFF haute rés. (L1 ~300 m), **annuel** | **2018 disponible** (AETI, E, T, NPP ; pas de 2017) | **Très pertinent** pour contrôler le cumul annuel 2018 et la partition $E/T$ (agréger vers $0{,}05^\circ$ ou bassin D8). |
| **Évapotranspiration** | **MODIS MOD16A2GF** (`data/validation/evapotranspiration/MOD16/raw/`) | **Disponible** (276 HDF) | 500 m, 8 jours | **Complète** (2017–2018) | Complémentaire uniquement (déjà connu pour biaiser en zone semi-aride). |
| **Humidité du sol (surface)** | **SMAP SPL3SMP_E** (`data/observations/SMAP_SPL3SMP_E/`) | **Disponible** (4 132 H5) | 9 km EASE-2, 1–3 j (AM/PM) | **Complète** (2015–2020) | **Référence SM prioritaire** (enjeu futur DA SMAP ; masque QC commun). |
| **Humidité du sol (surface)** | **ESA CCI v08.1 Combined** (`data/validation/soil_moisture/ESA_CCI/raw/ESACCI-*-fv08.1.nc`) | **Disponible dans `raw/`** *(note : les fichiers concaténés à la racine sont des stubs de 53 o)* | **$0{,}25^\circ$**, journalier | **Complète** (2015–2020) | Complémentaire multi-capteurs (agréger Noah-MP $\to 0{,}25^\circ$ ou grands bassins $> 3\,000\text{ km}^2$). |
| **Humidité du sol (surface/RZ)** | **ASCAT SWI** (`data/validation/soil_moisture/ASCAT/raw/c_gls_SWI_*`) | **Disponible** (archives ZIP V3.1.1 / V4.0.1) | **$0{,}10^\circ$**, journalier (indice SWI multi-profondeurs $T$) | **Complète** (2017–2018) | Complémentaire utile (indice de saturation/zone racinaire ; nécessite décompression). |
| **Humidité du sol in situ** | `data/validation/soil_moisture/in_situ/` | **Vide (0 fichier)** | — | Absente | Indisponible. |
| **Végétation / LAI / GPP** | **MODIS MCD15A2H** (`data/observations/MODIS_MCD15A2H/raw/`), **Copernicus LAI 300 m** (`data/validation/vegetation/Copernicus_LAI/`), **MODIS GPP** (`MOD17A2HGF`), **FLUXSAT GPP** (`0,25°`) | **Disponibles** | 500 m / 8 j (MODIS), 300 m / 10 j (Copernicus), $0{,}25^\circ$ / J (FLUXSAT) | **Complètes** (2017–2018) | **Pertinent en complément ciblé** (vérifier si `dveg=2` fait diverger le LAI entre R1–R4 et contrôle la transpiration `TVeg`). |
| **Stocks d'eau (TWS)** | **GRACE / GRACE-FO JPL RL06.3M** (`data/validation/water_storage/GRACE_GRACEFO/raw/`) | **Disponible** (mascons CRI) | Grille $0{,}50^\circ$ (résolution physique effective ~300 km), mensuel (trou inter-mission 2017-07 à 2018-05) | **Partielle** (gap GRACE $\to$ GRACE-FO sur mi-2017 à mai 2018) | **Faible pertinence pour 2018 seul** (gap de 11 mois + échelle trop grossière pour les sous-bassins). Réservé au pluriannuel 2016–2020 régional. |
| **Intercomparaison LSM** | **GLDAS** (`data/validation/lsm/GLDAS/`) | **Disponible** (CLSM025, CLSM10, NOAH025 partiel) | $0{,}25^\circ$–$1{,}0^\circ$ | Complète (CLSM) / partielle (NOAH) | Non prioritaire pour H3 (intercomparaison modèle-modèle). |

### C.3 Résultats, analyses et figures déjà disponibles (par variable)

Toutes les variables internes de Noah-MP (`Evap_tavg`, `ESoil_tavg`, `TVeg_tavg`, `ECanop_tavg`, `SoilMoist_tavg` [4 couches], `Qs_tavg`, `Qsb_tavg`, `LAI_tavg`, `GPP_tavg`, `TWS_tavg`, `GWS_tavg`, `WaterTableD_tavg`, `WT_tavg`, `TotalPrecip_tavg`) sont **déjà archivées au pas journalier** dans les sorties existantes `experiments/NorthMor/opl_hydrology_sensitivity/experiments/OL_R*/output/`.

| Thème multivariable | Ce qui existe déjà (réutilisable directement) | Manques réels à combler pour H3 (strict minimum) |
| :--- | :--- | :--- |
| **1. Précipitations et forçages** | `daily_precip_comparison_2018.csv`, `summary_precip_comparison_2018.csv` (IMERG vs MSWEP v2.8 vs ERA5-Land sur Lalla Chafia, Sidi Jabeur, Dar El Hamra) ; Figure **F2** (`precipitation_and_flood_events_2018.pdf`). Confirmation que IMERG capte les cumuls annuels à Lalla Chafia (+2,8 % vs MSWEP, $-0{,}8\%$ vs ERA5) mais est plus sec de $-17{,}8\%$ vs MSWEP à Sidi Jabeur. | Aucun retraitement bloquant pour H3 (forçage identique pour R1–R4). |
| **2. Ruissellement de surface $Q_s$ & 3. Drainage $Q_{sb}$** | `catchment_fluxes_multistation_daily_2018.csv` et `catchment_fluxes_multistation_summary_2018.csv` (toutes stations) ; Figures **F3** (`catchment_precipitation_runoff_streamflow_2018.pdf`) et **Fig4** (`fig4_monthly_qs_qsb_catchment_averages.pdf`). | **Déjà complet** pour l'analyse de partitionnement $Q_s/Q_{sb}$ sur Bouregreg et Sebou. |
| **4. Évapotranspiration et composantes** | `table_et_smap_evaluation_2018.md` (ET totale vs GLEAM v4.3a sur Lalla Chafia et Sidi Jabeur) ; Figure **Fig5** (`fig5_et_monthly_comparison_gleam_wapor.pdf`) ; script `compare_opl_physics_et_sm_wb_2018.py`. *(ET sur Bouregreg : +13,8 % à +31,9 % vs GLEAM, BATS le plus proche.)* | **Complément ciblé #1 :** Extraire les composantes `ESoil`, `TVeg`, `ECanop` des 4 schémas (déjà dans les NetCDF) + comparer au ratio $E/T$ WaPOR v3 2018 et étendre l'ET totale GLEAM v4.3a aux bassins du Haut Sebou (Aïn Timedrine, Dar El Hamra). |
| **5. Humidité du sol superficielle et profonde** | `table_et_smap_evaluation_2018.md` (couche 1 vs SMAP sur Lalla Chafia et Sidi Jabeur : $R = 0{,}88$–$0{,}91$, $R_{\text{anom}} = 0{,}76$–$0{,}80$, $\text{ubRMSD} = 0{,}043$–$0{,}049\text{ m}^3\text{/m}^3$) ; Figure **Fig6** (`fig6_surface_soil_moisture_smap_comparison.pdf`). | **Complément ciblé #2 :** Extraire l'évolution journalière des **couches profondes 2–4 (0,1–2,0 m)** des 4 schémas (explique la vidange printanière et la persistance de $Q_{sb}$ estival). Vérification optionnelle couche 1 sur Haut Sebou vs SMAP. |
| **6. Végétation et LAI** | `LAI_tavg` et `GPP_tavg` présents dans les sorties R1–R4 ; MODIS MCD15A2H et Copernicus LAI 300 m disponibles localement ; aucune figure inter-schémas R1–R4 encore produite. | **Complément ciblé #3 :** Diagnostic léger de la différence de `LAI_tavg` entre R1–R4 sur les bassins cibles (si l'écart inter-schémas est $< 5\%$, inutile de développer une validation MODIS complète en H3 ; s'il est significatif, comparer à MODIS/Copernicus agrégé par bassin). |
| **7. Stocks d'eau & 8. Bilans hydriques** | `table_water_balance_2018.md` (fermeture $< 0{,}13\%$ sur Lalla Chafia et Sidi Jabeur ; $\Delta S_{\text{soil}}$, $\Delta S_{\text{gw}}$) ; bilans volumiques HyMAP-3 pour SIMGM (`table_h2_2bc_bilan_volumique_annuel_2018.csv`). | **Complément ciblé #4 :** Étendre `table_water_balance_2018` au Haut Sebou (Aïn Timedrine, Dar El Hamra) et calculer le bilan volumique HyMAP-3 (`RiverStor`, `FloodStor`, résidu) pour R2, R3, R4. |
| **9. Débits fluviaux** | Jeu complet sous **HyMAP-2** (`F1A`, `F1B`, `F2`, `F3`, `F4`, `F5`, `F5b`, `F6`, `F7`, `table_multistation_metrics_2018.csv`) + benchmark **HyMAP-3** pour SIMGM uniquement (`benchmark_h2_2bc/`). | **Cœur de H3 :** Produire l'évaluation complète des 4 schémas sous **HyMAP-3 standard** selon le protocole de la Partie A. |

### C.4 Figures et tableaux utiles (chemins réutilisables)

- **Scripts réutilisables :**
  - `experiments/NorthMor/opl_hydrology_sensitivity/postproc/scripts/compare_opl_physics_et_sm_wb_2018.py` (ET, SMAP, bilan hydrique).
  - `experiments/NorthMor/opl_hydrology_sensitivity/postproc/multistation/scripts/extract_multistation_fluxes.py`, `evaluate_multistation_performance.py`, `generate_multistation_figures.py`, `generate_f5_f7_deliverables.py`.
  - `experiments/NorthMor/routing/scripts/audit_h2_2a_mise_en_regime.py` et `eval_h2_2bc_hydrologie.py` (extraction et bilan volumique HyMAP-3).
- **Figures existantes à conserver sans recalcul :**
  - `experiments/NorthMor/opl_hydrology_sensitivity/postproc/figures/fig5_et_monthly_comparison_gleam_wapor.pdf`
  - `experiments/NorthMor/opl_hydrology_sensitivity/postproc/figures/fig6_surface_soil_moisture_smap_comparison.pdf`
  - `experiments/NorthMor/opl_hydrology_sensitivity/postproc/multistation/figures/precipitation_and_flood_events_2018.pdf` (F2)
  - `experiments/NorthMor/opl_hydrology_sensitivity/postproc/multistation/figures/catchment_precipitation_runoff_streamflow_2018.pdf` (F3)
  - `experiments/NorthMor/opl_hydrology_sensitivity/postproc/multistation/figures/f5_discontinuity_and_continuity_check_en.pdf` (F5)
  - `experiments/NorthMor/routing/plots/benchmark_h2_2bc/figures/f1_hydrogrammes_8stations_2018.pdf` .. `f4_cartes_debits_moyens_et_differences_2018.pdf`

### C.5 Interprétation physique

Les résultats multivariables déjà acquis sur le Bouregreg montrent un mécanisme couplé clair :
- **Conservation et cohérence de surface :** Les quatre schémas ferment le bilan hydrique à $< 0{,}13\%$ et reproduisent presque à l'identique la dynamique d'humidité superficielle SMAP ($R \approx 0{,}88$–$0{,}91$, $\text{ubRMSD} \approx 0{,}043$–$0{,}049\text{ m}^3\text{/m}^3$). Le choix du schéma hydrologique ne compromet donc pas l'assimilabilité future de SMAP.
- **Compromis $Q_s$ vs ET :** Tous les schémas surestiment l'ET par rapport à GLEAM v4.3a (+13,8 % à +31,9 %). **BATS** et **SIMTOP**, en évacuant plus rapidement l'eau par ruissellement superficiel ($Q_s$) lors des épisodes pluvieux, réduisent la disponibilité en eau dans le sol pour l'ET et rapprochent ainsi l'ET simulée de GLEAM v4.3a — alors que **SIMGM** et **Schaake96** infiltrent davantage et alimentent une ET plus élevée.
- **Clé manquante sur le Haut Sebou :** Le déficit volumique massif observé dans le Sebou ($-76\%$ à $-86\%$ sous SIMGM, réduit à $-26\%$ à $-54\%$ sous BATS) peut combiner : (i) une surestimation de l'ET, (ii) une sous-estimation orographique d'IMERG dans le Moyen Atlas, et (iii) des transferts karstiques inter-bassins. L'extension ciblée du bilan hydrique et d'ET (GLEAM/WaPOR) au Haut Sebou permettra de séparer ces contributions.

### C.6 Note de travail (Hypothèses, limites et tests ultérieurs)

- **Incertitude des produits ET :** GLEAM v4.3a et WaPOR v3 divergent parfois entre eux en milieu semi-aride/montagnard ; utiliser les deux comme **fourchette de plausibilité** plutôt que comme vérité terrain absolue.
- **GRACE écarté pour 2018 :** En raison de la lacune instrumentale entre GRACE et GRACE-FO (juil. 2017 – mai 2018) et de la résolution effective (~300 km), GRACE ne sera mobilisé que lors de la validation pluriannuelle régionale (2016–2020).
- **ESA CCI et ASCAT :** Gardés en réserve pour la phase pluriannuelle ou en cas d'ambiguïté entre SMAP et Noah-MP ; non prioritaires pour H3 puisque SMAP est déjà exploité et constitue l'observation cible de l'assimilation.
- **Fichiers stubs repérés :** Ne pas utiliser `data/validation/evapotranspiration/GLEAM/E_*_GLEAM_v3.7a.nc` (44 octets) ni les fichiers concaténés racine `data/validation/soil_moisture/ESA_CCI/ESACCI-*.nc` (53 octets) ; pointer exclusivement vers les sous-répertoires `raw/`.

---

## Partie D — Stratégie de Sélection Multicritère (Approche Pareto et Compromis)

### D.1 Question scientifique

Comment sélectionner (ou restreindre) la paramétrisation hydrologique Noah-MP la plus pertinente pour les bassins marocains face à des **objectifs potentiellement antagonistes** (crues vs étiages vs récessions vs bilan volumique vs cohérence ET/SM) et à des **régimes hydroclimatiques contrastés**, sans recourir à une pondération scalaire arbitraire ?

### D.2 Méthodologie de sélection en quatre étapes

> **Principe fondamental :** Aucun score global pondéré arbitraire ($w_1 \text{KGE} + w_2 \text{MAE} + \dots$) n'est imposé, car le classement final dépendrait artificiellement des poids choisis. Le meilleur schéma n'est pas nécessairement celui qui maximise le NSE ou le KGE annuel.

#### Étape 1 — Filtres de viabilité physique (*satisficing* minimal)

Un schéma n'est admissible pour la suite que s'il satisfait simultanément trois garde-fous non compensables :
1. **Intégrité numérique et conservation :** $|\epsilon_{\text{NoahMP}}|/P < 1\%$ et $|\epsilon_{\text{HyMAP3}}|/V_{\text{in}} < 1\%$, continuité temporelle sans artefact.
2. **Non-régression sur l'humidité de surface (prérequis SMAP DA) :** $R_{\text{SMAP}} \ge 0{,}80$ et $\text{ubRMSD}_{\text{SMAP}} \le 0{,}06\text{ m}^3\text{/m}^3$ sur les bassins évalués.
3. **Plausibilité énergétique/hydrique :** absence de dégradation sévère de l'ET (biais ET restant dans l'enveloppe raisonnable des incertitudes satellitaires GLEAM/WaPOR).

#### Étape 2 — Construction du vecteur d'objectifs à minimiser (par régime)

Pour chaque régime hydroclimatique représentatif — **(1) Bouregreg pérenne subhumide** (Lalla Chafia, journalier), **(2) Bouregreg/Grou semi-aride intermittent** (Sidi Jabeur, journalier) et **(3) Haut Sebou montagnard/karstique** (Aïn Timedrine, Dar El Hamra, Pont de Mdez, Azzaba, mensuel) — on évalue le vecteur d'erreur $\mathbf{J}(m)$ à minimiser sur les **indicateurs prioritaires** :

- **Stations journalières :**
  $$\mathbf{J}_{\text{daily}}(m) = \Big( \underbrace{1 - \text{KGE}_{\text{wet}}}_{\text{Crues saison}}, \ \underbrace{1 - \text{KGE}_{P75}}_{\text{Hauts débits}}, \ \underbrace{\text{med}(|\varepsilon_{\text{peak}}|)}_{\text{Pics}}, \ \underbrace{\text{MAE}_{\text{dry}}}_{\text{Étiages}}, \ \underbrace{|\varepsilon_{\tau}|}_{\text{Récessions}}, \ \underbrace{|\text{PBIAS}_{\text{ann}}|}_{\text{Bilan vol.}}, \ \underbrace{|\text{Biais}_{ET}|}_{\text{Cohérence ET}} \Big)$$
- **Stations mensuelles (Sebou) :**
  $$\mathbf{J}_{\text{monthly}}(m) = \Big( 1 - \text{KGE}_{\text{wet}}, \ |\text{PBIAS}_{\text{ann}}|, \ \text{MAE}_{\text{dry}}, \ |\text{Biais}_{ET}| \Big)$$

#### Étape 3 — Analyse de dominance de Pareto et identification du front de compromis

- **Définition de dominance :** Un schéma $m_A$ **domine au sens de Pareto** un schéma $m_B$ ($m_A \prec m_B$) sur un régime donné si et seulement si $J_k(m_A) \le J_k(m_B)$ pour tous les critères $k$ et $J_{k^*}(m_A) < J_{k^*}(m_B)$ pour au moins un critère $k^*$.
- **Utilisation scientifique :**
  - Tout schéma **strictement dominé** sur l'ensemble des régimes (ou quasi dominé sur la quasi-totalité des axes majeurs) est écarté comme candidat de référence (conservé uniquement comme baseline historique si pertinent).
  - Les schémas appartenant au **front de Pareto** définissent l'ensemble des compromis scientifiquement défendables. On analyse alors explicitement les **taux marginaux d'arbitrage** (ex. : *quel gain sur les pics de crue et le déficit du Sebou obtient-on en contrepartie de quel surcroît de biais volumique ou de dégradation des étiages ?*).

#### Étape 4 — Règle de décision finale transparente (différée après exécution HyMAP-3)

Sur la base du front de Pareto obtenu **sous HyMAP-3 standard**, trois issues scientifiques sont anticipées et balisées à l'avance :
1. **Un schéma domine ou présente le meilleur compromis robuste multi-bassins** (pas de défaillance rédhibitoire sur aucun axe prioritaire) $\rightarrow$ retenu comme configuration Open-Loop candidate principale pour le test pluriannuel avec spin-up dédié.
2. **Deux schémas restent sur le front de Pareto selon le régime** (ex. un meilleur sur Bouregreg humide et l'autre sur Grou semi-aride / Haut Sebou) $\rightarrow$ retenir **un duo de candidats** (primaire + alternatif) pour l'évaluation pluriannuelle 2016–2020 avant sélection finale pour l'assimilation SMAP, afin de ne pas trancher prématurément sur une seule année humide (2018).
3. **Tous les schémas échouent sur un processus commun** (ex. assecs absolus ou déficit karstique du Sebou) $\rightarrow$ attribuer explicitement cette erreur résiduelle aux limites structurales communes (forçage, karst, prélèvements, pertes en rivière) plutôt qu'au choix de `opt_run`.

### D.3 Résultats disponibles (aperçu préliminaire HyMAP-2 uniquement — aucun classement H3)

Les résultats antérieurs sous **HyMAP-2** (`linres=0`, sans récessions ni HyMAP-3) montrent déjà l'existence de compromis nets qu'il faudra réévaluer entièrement sous HyMAP-3 :
- **Crues & volume Sebou :** `SIMTOP` et `BATS` améliorent nettement la réponse aux crues et réduisent le déficit du Sebou par rapport à `SIMGM`, mais `BATS` surestime les volumes à Lalla Chafia ($+65{,}6\%$).
- **Étiages :** `Schaake96` produit le débit estival le plus faible (le plus proche des observations en été dans le Bouregreg) grâce à un drainage printanier plus rapide, mais sous-estime fortement les crues à Sidi Jabeur et le volume du Sebou.
- **Cohérence ET/SMAP :** Les quatre schémas préservent la dynamique SMAP ; `BATS` puis `SIMTOP` présentent les biais d'ET les plus faibles face à GLEAM v4.3a.

**Aucun classement définitif n'est établi à ce stade :** le stockage en plaine d'inondation d'HyMAP-3 pouvant modifier substantiellement les pics, les délais et les récessions, la matrice de Pareto officielle ne sera construite qu'après exécution des 3 runs HyMAP-3 restants.

### D.4 Figures et tableaux utiles (à produire après routage HyMAP-3)

1. **Matrice de synthèse multicritère (heatmap normalisée par rang/erreur, sans score agrégé)** : 4 schémas $\times$ 7 indicateurs prioritaires, séparée par régime (Lalla Chafia, Sidi Jabeur, Haut Sebou).
2. **Plans de Pareto 2D** : (a) `1 - KGE_P75` (crues) vs `MAE_dry` (étiages) ; (b) `|PBIAS_ann|` vs `|ε_τ|` (récessions) ; (c) `1 - KGE_wet` vs `|Biais_ET|`.
3. **Profils en coordonnées parallèles** permettant au lecteur de visualiser immédiatement les forces, limites et compromis de chaque schéma sans agrégation arbitraire.

### D.5 Interprétation physique

La structure du front de Pareto reflète directement l'architecture physique des quatre schémas de Noah-MP :
- **SIMGM (`opt_run=1`)** : aquifère explicite lent $\rightarrow$ amortissement excessif des crues ($Q_s$ quasi nul) et vidange lente prolongeant les étiages.
- **SIMTOP (`opt_run=2`)** : fraction saturée topographique sous-maille $\rightarrow$ compromis naturel entre saturation progressive en crue et recharge modérée.
- **Schaake96 (`opt_run=3`)** : infiltration VIC + drainage gravitaire libre $\rightarrow$ forte vidange printanière asséchant la colonne avant l'été (favorable aux étiages), mais faible capacité de ruissellement de crue sur sols secs.
- **BATS (`opt_run=4`)** : ruissellement non linéaire en $(\theta/\theta_{\text{sat}})^4$ + drainage libre $\rightarrow$ forte réactivité en crue (favorable aux bassins semi-arides et au déficit du Sebou), au risque d'excès volumique en bassin humide.

### D.6 Note de travail (Hypothèses, limites et tests ultérieurs)

- **Stabilité du front de Pareto dans le temps :** Un schéma optimal en année humide (2018) peut se comporter différemment en année sèche (2016 ou 2019–2020). Le front de Pareto H3 servira à **éliminer les schémas dominés** et à sélectionner 1 ou 2 candidats pour une validation pluriannuelle complète.
- **Interaction schéma × routeur :** Si le front de Pareto sous HyMAP-3 diffère significativement du front sous HyMAP-2 (par ex. en raison de l'écrêtement en plaine d'inondation), cette interaction sera documentée avant toute décision sur les paramètres hydrauliques LDT.

---

## Synthèse Hiérarchisée des Notes de Travail (À Traiter Ultérieurement)

> Conformément au principe d'avancement efficace, **aucun de ces tests complémentaires ne doit être lancé avant l'achèvement de l'évaluation H3 des quatre schémas sous HyMAP-3**.

### Priorité P0 — À surveiller immédiatement lors de l'exécution et de l'évaluation H3 (critique pour la validité de la comparaison)
1. **Contrôle de mise en régime et de fermeture volumique HyMAP-3 de R2, R3, R4 :** Vérifier `Residu_Exact_Pct < 0.01%` et la variation $\Delta S_{\text{FLD}}$ en 2018 (via `audit_h2_2a` / `eval_h2_2bc`) dès la fin des 3 jobs SLURM.
2. **Contrôle de la convention calendaire HyMAP-3 ($t_{\text{sim}} = t_{\text{file}} - 1\text{ j}$) :** Appliquer strictement le même décalage que dans `eval_h2_2bc_hydrologie.py` et vérifier l'absence de déphasage artificiel d'un jour sur $\Delta t_{\text{peak}}$.
3. **Respect strict de l'échantillon commun et des masques QC :** Tous les seuils ($P_{75}, P_{90}, P_{95}$), fenêtres de crue, segments de récession et jours SMAP valides doivent être figés à partir des observations et appliqués à l'identique aux 4 schémas.

### Priorité P1 — À réaliser dans la phase suivante (H4 : consolidation pluriannuelle avant DA SMAP)
4. **Spin-ups Noah-MP dédiés par schéma candidat :** Lever la limite du restart SIMGM commun au 01/01/2017 pour le(s) 1 ou 2 schéma(s) retenu(s) sur le front de Pareto (vérifier l'équilibre des stocks $\Delta S_{\text{soil}}$, $\Delta S_{\text{gw}}$ et des étiages).
5. **Extension pluriannuelle 2016–2020 (années sèches + humides) :** Tester la robustesse du front de Pareto sur un cycle hydroclimatique complet et introduire GRACE à l'échelle régionale `NorthMor`.
6. **Analyse du déficit régional du Haut Sebou :** Combiner le bilan hydrique étendu (ET GLEAM/WaPOR + pluie orographique + géologie karstique) pour dissocier erreur de modèle, erreur de forçage et pertes karstiques/pompages.

### Priorité P2 — Explorations différées (en fin de programme ou travaux futurs)
7. **Diagnostic de l'interaction `schéma Noah-MP × plaines d'inondation HyMAP-3` vs `HyMAP-2` :** Comprendre l'atténuation supplémentaire observée sous HyMAP-3 dans le Bouregreg (paramètres géométriques de lit et plaine LDT).
8. **Sensibilité au forçage précipitation et aux paramètres LDT :** Uniquement si nécessaire après sélection du schéma Noah-MP de référence.
9. **Installation et qualification de HyMAP-3 Faster :** Reportées à la toute fin du travail, conformément aux décisions arrêtées.
10. **Modélisation de l'intermittence (pertes en rivière / prélèvements) :** Piste de recherche/discussion avec Augusto Getirana, hors périmètre immédiat de la sélection Open-Loop.

---

## Prochaine Étape Proposée (H3-Exécution & Analyse)

Après validation de ce protocole H3 :

1. **Soumettre les 3 jobs SLURM HyMAP-3 restants** (`run_hymap3_noahmp_r2_simtop.sh`, `run_hymap3_noahmp_r3_schaake96.sh`, `run_hymap3_noahmp_r4_bats.sh` — ~12 min chacun en parallèle sur 16 cœurs MPI), tout en réutilisant directement `benchmark_h2_hymap3_standard` pour `R1 (SIMGM)`.
2. **Exécuter un script unique d'évaluation H3** (réutilisant les modules existants de `eval_h2_2bc_hydrologie.py` et `evaluate_multistation_performance.py`) pour calculer :
   - la fermeture volumique HyMAP-3 des 4 schémas ;
   - l'ensemble des métriques prioritaires et complémentaires des 4 axes (Crues, Étiages JJAS/JJA, Récessions $\tau_{\text{fast}}/\tau_{\text{slow}}/b$, Cohérence physique ET/composantes/SM profonde/LAI/bilan étendu au Sebou) ;
   - la matrice multicritère et les diagrammes de Pareto sans classement pondéré arbitraire.
3. **Produire le rapport de résultats H3** pour arrêter le(s) schéma(s) candidat(s) avant le passage à la validation pluriannuelle avec spin-up dédié.
