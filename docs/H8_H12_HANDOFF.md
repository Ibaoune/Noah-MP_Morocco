# H8.3–H12 — Document de clôture et de reprise (`HANDOFF`)

**Date :** 5 décembre 2026  
**Répertoire racine :** `/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco`  
**Branche Git :** `hydro-ref-hymap3` *(aucune écriture Git effectuée ; aucun résultat historique modifié)*

---

## 1. État final de toutes les phases (0 job SLURM actif)

| Phase | Statut | Détails & Job IDs SLURM |
| :--- | :---: | :--- |
| **H0–H7 (+ révision)** | **`TERMINÉE`** | Qualification LISF/HyMAP-3, protocole H3, étude exploratoire 2018 révisée |
| **H8.1** | **`TERMINÉE`** | `FP0` rejeté (piège latéral statique `×5–8 FloodStor`) ; `docs/H8_1_FLOODPLAIN_SENSITIVITY.md` |
| **H8.2** | **`TERMINÉE & CORRIGÉE`** | Bilans volumiques instantanés (`Job 8479322`, `≤ 0,002 %` `kinematic`), provenance LDT (`0,50 m` / `0,10416` sur `99,94 %`), rejet `INER FP2` (`Q=0`). Double référence : `HyMAP-2 L0` + `HyMAP-3 FP1`. |
| **H8.3 (Surface 2005–2020)** | **`TERMINÉE — 51/51 COMPLETED`** | `R2_SIMTOP` (`8479251`–`8479267`), `R3_SCHAAKE96` (`8479268`–`8479284`), `R4_BATS` (`8479285`–`8479301`) : `11/11` spin-up + `3/3` portes **`PASS`** (`8479262`, `8479279`, `8479296`) + `5/5` prod validés (`VALIDATED_YYYY.json` + restarts SHA256). |
| **H8.3 (Remap & 8 Routages)** | **`TERMINÉE — 9/9 COMPLETED`** | Remap 4 schémas `2015–2020` (`8479372`, `3m56s`, `0` flux négatif) + 4 `HyMAP-2 L0` (`8479373`–`8479376`) + 4 `HyMAP-3 FP1` (`8479377`–`8479380`), `coldstart 2015-01-01`. |
| **H9 (Multi-annuel 4 schémas)** | **`TERMINÉE`** | `Job 8479547` (`1h15m36s`, `2026-12-04 18:57:20`) + extensions `h9_h12_final_exploitation.py` (`WaPOR v3`, `ESA CCI`, `ASCAT`, composantes ET, 20 crues isolées `2016–2020`, preuve `float32 WA` `SIMGM`). |
| **H10 (Pareto final 2016–2020)** | **`TERMINÉE`** | Front 5 ans invariant `{SIMTOP, Schaake96, BATS}` + robustesse 32 cas (**`BATS` domine `SIMTOP` hors `2018`** ; `Schaake96 32/32`, `BATS 31/32`, `SIMTOP 22/32`, `SIMGM 13/32`). |
| **H11 (Sensibilités & Faster)** | **`TERMINÉE`** | Priorisation `P0`/`P1`/`P2` actualisée sur `2016–2020` + protocole `HyMAP-3 Faster` (non installé). |
| **H12 (Synthèse, Figures, Article & ZIP)** | **`TERMINÉE`** | 12 questions scientifiques + registre 10 hypothèses + plan d'article & abstract anglais + `F01`–`F12` & `FS01`–`FS04` (PNG 300 dpi + PDF) + **`NoahMP_HyMAP_Multiyear_2016_2020_Final.zip`** vérifié. |

---

## 2. Décision scientifique de référence à retenir pour la suite

- **Binôme Open-Loop recommandé (`HyMAP-2 linres=0` provisoire ; `HyMAP-3 FP1` comparatif technique) :**
  - **Principal :** **`R4 — BATS`** (`31/32` Pareto, domine `SIMTOP` hors `2018`, meilleur Sidi Jabeur `5/5` ans, Haut-Sebou, crues `P90/P95`, ET GLEAM) — défaut : `+66 %` Lalla Chafia.
  - **Complémentaire étiages/sécheresses :** **`R3 — Schaake96`** (`32/32` Pareto, meilleur JJAS `0,92 m³/s`, récessions `71,2 %`, LC sec `−17,8 %`) — défaut : `−53 %` SJ et `−76 %` Sebou (`SLOPE=0,10`).
  - **Compromis volumique 5 ans :** **`R2 — SIMTOP`** (`|PBIAS| = 19,2 %` sur 5 ans, seul à dominer `SIMGM` sur `2016–2020`, mais dominé par `BATS` hors `2018` et `+83,8 %` LC sec).
  - **Archive historique DA :** **`R1 — SIMGM`** (conservé intact pour continuité `DA_cdf_noirr_2016_2020`).

---

## 3. Suite logique priorisée (hors session — aucune action lancée)

1. **`P0` (avant soumission article / révision routeur) :**
   - Test de forçage pluviométrique **`ERA5 hourly` / `MSWEP 3h`** (`2017–2020`, `BATS` + `Schaake96`, `~640 CPU-h`) pour séparer expérimentalement forçage orographique vs karst dans le Haut-Sebou et tester le biais sec `2019–2020` du Bouregreg.
   - Régénération physiquement fondée du **LDT `HyMAP-3` semi-aride** + validation croisée **`Sentinel-1` / `JRC GSW`**.
2. **`P1` (renforcement article) :**
   - Test isolé **`Schaake96 SLOPE = 0,35`** via copie `GENPARM_slope035.TBL` (`ligne 4 : 0.1 → 0.35`, zéro recompilation, `~576 CPU-h`).
3. **Transition assimilation de données SMAP (EnKF) :**
   - **Recalcul obligatoire des CDF `2016–2020` propres au schéma** sur `16 030` points terre NorthMor (garde-fou `check_cdf_domain.py`).
   - Runs EnKF en miroir : `SIMGM` (archive) vs `BATS` et `Schaake96` sous `HyMAP-2 linres=0`.
4. **Rédaction article (`docs/PAPER_HYDROLOGY_OUTLINE.md`) :**
   - Remplacer les marqueurs `[Réf. à insérer]` par les références vérifiées Zotero/BibTeX.
   - Effectuer les opérations Git (`git status` / `commit`) uniquement sur instruction explicite.

---

## 4. Commandes reproductibles (post-traitement & archivage uniquement)

```bash
# Reconstruire et auditer l'archive finale :
/home/mohammad.elaabaribao/.conda/envs/postproc_env/bin/python \
  experiments/NorthMor/h12_final/scripts/build_multiyear_final_zip.py
```
