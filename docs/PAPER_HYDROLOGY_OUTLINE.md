# Plan détaillé d'article scientifique — Hydrologie Noah-MP–HyMAP au Maroc

**Statut :** Proposition structurée prête à rédiger (aucune référence bibliographique ni DOI inventés ; les citations exactes devront être vérifiées dans Zotero/BibTeX lors de la rédaction finale).

---

## 1. Titre provisoire

**Disentangling forcing, land-surface runoff parameterization, and river–floodplain hydraulics in semi-arid Moroccan basins with Noah-MP and HyMAP (2016–2020)**  
*(Titre alternatif orienté assimilation : Building a physically consistent Noah-MP–HyMAP hydrological baseline in semi-arid North Morocco prior to SMAP soil moisture assimilation)*

**Revues cibles :** *Hydrology and Earth System Sciences (HESS)* ou *Journal of Hydrology* (alternative : *Water Resources Research* ou *Journal of Hydrometeorology*).

---

## 2. Message scientifique central (3 découvertes principales)

1. **Hiérarchie des sources d'erreur en milieu semi-aride méditerranéen :** dans les bassins marocains (Bouregreg et Haut-Sebou), les erreurs de débit simulé résultent de l'interaction de trois facteurs distincts : (i) l'incertitude des précipitations en relief montagneux et en années sèches (écart inter-produits IMERG/MSWEP/ERA5 de `146–362 mm/an` dans le Moyen Atlas ; décrochage IMERG `−20 % à −37 %` en 2019–2020), (ii) la paramétrisation du drainage souterrain dans Noah-MP (`SIMGM` vs `SIMTOP` vs `Schaake96` vs `BATS`), et (iii) la géométrie hydraulique globale de HyMAP-3 en contexte semi-aride.
2. **Diagnostic hydraulique de HyMAP-3 en climat semi-aride (contribution méthodologique majeure) :** les lois allométriques globales appliquées à des débits de référence faibles (`Q_ref`) bloquent `HYMAP_river_height` au plancher `0,50 m` et `HYMAP_river_roughness` au plafond `0,10416` sur `99,94 %` des mailles, tout en rétrécissant la largeur chenal lors de la fusion satellitaire (`rivwth_merged`). Couplé à la géométrie du premier bin de plaine de HyMAP-3 (`FP1`), ce paramétrage provoque un débordement quasi permanent, un sur-stockage en plaine (`~1 200 Mm³`), une atténuation sévère des crues et un ralentissement des récessions (`×3–10`). La désactivation de la plaine (`FP0`) aggrave le piège latéral statique, `local inertia FP1` aggrave le stockage (`fslpmax = 1e-5`), et `local inertia FP2` (chenal–plaine fusionné) présente un blocage numérique sévère. L'ajustement physique isolé de la profondeur à pleins bords (`rivhgt`) ou de la rugosité (`rivman`) réduit drastiquement ce sur-stockage sans calibration aveugle.
3. **Sélection multicritère Pareto sans score arbitraire (et piège de l'année unique) :** aucun des 4 schémas Noah-MP ne domine partout (`SIMGM` est dominé en raison d'un drainage estival permanent qui explose en années sèches `2019–2020` : `+130 %` à Lalla Chafia malgré `+4 %` sur 5 ans ; `SIMTOP`, `Schaake96` et `BATS` forment le front de Pareto selon le compromis crues/étiages/ET/volumes). La découverte du blocage `SLOPETYP=1` (`SLOPE=0,10` codé en dur) explique physiquement le faible drainage de `Schaake96` malgré un sol profond plus humide.

---

## 3. Structure détaillée de l'article

### Section 1 — Introduction
- Enjeux de la modélisation hydrologique à méso-échelle en Afrique du Nord semi-aride (crues éclairs, étiages sévères, sécheresses pluriannuelles, préparation à l'assimilation SMAP).
- Limites des approches qui assimilent SMAP sur une configuration hydrologique Open-Loop non diagnostiquée (risque de masquer des biais structurels de drainage ou de routage).
- Questions scientifiques (Q1 forçages, Q2 paramétrisations Noah-MP, Q3 hydraulique HyMAP-2 vs HyMAP-3, Q4 robustesse multi-annuelle et compromis multicritères).

### Section 2 — Study Area, Data, and Modeling Framework
- **Domaine NorthMor (5 km, `121×181` LSM, `120×180` HyMAP) :** gradients climatiques et hydrogéologiques (Bouregreg imperméable/semi-aride vs Haut-Sebou karstique du Moyen Atlas vs plaine du Gharb).
- **Données d'évaluation :** 10 stations hydrométriques ABH qualifiées (audit transparence incluant détection du doublon `Ain Loudah`/`S.M. Cherif`), précipitations (`IMERG V07B`, `MSWEP`, `ERA5`), ET (`GLEAM v4.3a`, `WaPOR v3`), humidité du sol (`SMAP SPL3SMP_E` sur masque D8 natif EASE-2 9 km), `GRACE/GRACE-FO`.
- **Modèles et protocole expérimental :** LISF / Noah-MP 4.0.1 (`opt_run = 1, 2, 3, 4` ; tableau exact des équations Fortran et paramètres effectifs) couplé en mode hors-ligne à HyMAP-2 (`linres=0`) et HyMAP-3 (`FP1`, `FP0`, `rivhgt`, `rivman`, `local inertia FP1/FP2`).

### Section 3 — Methodology
- Évaluation sur supports spatiaux communs stricts (agrégation conservative fine → grossière, aucune interpolation des produits grossiers).
- Métriques orientées processus : bilan de masse exact, crues isolées (avec contrôle explicite des deux bords de fenêtre), étiages à seuils symétriques, récessions strictement appariées et sous-ensemble commun valide (zéro exclusion silencieuse), dominance de Pareto sans pondération arbitraire.

### Section 4 — Results
- **4.1. Interannual precipitation variability and product divergence (2016–2020) :** classification objective (`2018` au 92,5e centile vs `2017/2019/2020` secs), déficit orographique du Moyen Atlas.
- **4.2. Hydraulic anatomy of HyMAP-3 vs HyMAP-2 in semi-arid basins :** provenance des paramètres LDT (`0,50 m`, `0,10416`, `rivwth_merged`), diagnostic 5 mailles, sensibilités isolées (`FP0`, `rivhgt`, `rivman`, `local inertia FP1/FP2`) et stabilité du classement des schémas.
- **4.3. Process-based evaluation of the four Noah-MP runoff schemes :** bilan hydrique, partitionnement `Qs/Qsb`, contraste biais ET humide vs sec, validation SMAP D8 et GRACE, découverte `SLOPE=0,10` sur `Schaake96`.
- **4.4. Streamflow skill, multi-year temporal robustness (2016–2020), and Pareto trade-offs :** compensation d'erreurs de `SIMGM` entre `2018` et `2019–2020`, persistance du déficit du Haut-Sebou, front de Pareto multi-routeurs.

### Section 5 — Discussion
- Processus non représentés hiérarchisés (géométrie hydraulique, karst du Moyen Atlas, forçage orographique, irrigation vue par WaPOR, barrages, pertes par transmission).
- Implications directes pour l'assimilation de données SMAP : pourquoi une faible différence en `SM1` entre schémas ne garantit nullement une réponse hydrologique identique à l'EnKF, et pourquoi le passage de `SIMGM` (nappe `WA` active) à `SIMTOP`/`Schaake96` (colonne 0–2 m seule) modifie la propagation des incréments.

### Section 6 — Conclusions
- Configuration Open-Loop de référence recommandée (avec statut explicite provisoire vs validé post-H8.3) et recommandations concrètes pour les applications HyMAP-3 en régions semi-arides.

---

## 4. Liste proposée des figures principales (6–7) et supplémentaires (4–5)

- **Fig. 1 :** Domaine NorthMor, stations ABH qualifiées, variabilité pluviométrique 2016–2020 et divergence IMERG/MSWEP/ERA5 (`H9_fig1`).
- **Fig. 2 :** Cartes LDT et profils longitudinaux Bouregreg & Sebou — provenance du plancher `0,50 m`, du plafond `0,10416` et de `rivwth_merged` (`H8_2_fig1` + `H8_2_fig2`).
- **Fig. 3 :** Diagnostic 5 mailles chenal–plaine `HyMAP-2 L0` vs `HyMAP-3 FP1` (`H8_2_fig3`).
- **Fig. 4 :** Impact des variantes hydrauliques HyMAP-3 (`FP1`, `RivHgt`, `RivMan`, `Iner FP1/FP2` vs `H2_L0`) sur hydrogrammes, stocks et scores (`H8_2_fig4` + `H8_2_fig6`).
- **Fig. 5 :** Validation multivariable 2016–2020 (ET saison humide vs sèche GLEAM, SMAP D8 9 km, GRACE TWSA) et mécanismes `Qs/Qsb` des 4 schémas (`H9_fig2` + `H5/H6`).
- **Fig. 6 :** Hydrogrammes 2016–2020 et robustesse temporelle 2016–2017 vs 2018 vs 2019–2020 (`H9_fig3` + `H9_fig4`).
- **Fig. 7 :** Plans de Pareto multicritères des 4 schémas selon le routeur HyMAP (`H10_fig1`).
- **Supplémentaire (S1–S5) :** Effet piège latéral `FP0` (`H8_1`), séries journalières de stock `H8_2_fig5`, cartes d'anomalies ET/SMAP 2018 (`H5 rev`), détail des segments de récession appariés, table Fortran complète (`H6`).
