#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Construction et verification integrale de l'archive finale :
  NoahMP_HyMAP_Multiyear_2016_2020_Final.zip

Inclut l'ensemble des resultats definitifs H8.3-H12 (61/61 jobs SLURM COMPLETED,
ExitCode 0:0, 4 schemas Noah-MP x 2 routeurs harmonises 2016-2020) :
- 00_executive_summary : synthese finale H12 (12 Q&A + registre hypotheses) & handoff
- 01_reports           : H3, H8.1, H8.2, H8.3, H9, H10, H11, H12
- 02_reference_configuration : config Open-Loop de reference & template LISF
- 03_figures_main      : 12 figures curées finales (F01..F12, PNG 300 dpi + PDF)
- 03_figures_supplementary : figures supplementaires (FS01..FS04 + H8.2/H9/H10)
- 04_tables            : H8.2, H8.3 (incl. 3 SPINUP_GATE_SUMMARY.json & diagnostics),
                         H9 2016-2020 (4 schemas), H10 (Pareto + 32 cas), H12
- 05_configs_and_jobs  : configs & scripts SLURM reproductibles
- 06_scripts           : tous les scripts Python de post-traitement et verification
- 07_paper_and_logs    : plan d'article + abstract anglais, journal, RUNS, CHANGELOG
- MANIFEST.csv & README.md

Exclut strictement : donnees protegees ABH/meteo, NetCDF/HDF5/GeoTIFF/GRIB,
restarts, binaires compiles, caches (__pycache__).
"""

import csv
import glob
import hashlib
import os
import shutil
import zipfile

BASE_DIR = "/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco"
STAGE_DIR = os.path.join(BASE_DIR, "experiments/NorthMor/h12_final/zip_staging_multiyear")
ZIP_PATH = os.path.join(BASE_DIR, "NoahMP_HyMAP_Multiyear_2016_2020_Final.zip")

FORBIDDEN_EXTS = {
    ".nc", ".nc4", ".hdf", ".h5", ".he5", ".tif", ".tiff", ".grb", ".grib", ".grib2",
    ".bin", ".exe", ".o", ".mod", ".a", ".so", ".pyc", ".pyo", ".xlsx", ".xls",
    ".zip", ".tar", ".gz", ".npz"
}
FORBIDDEN_TOKENS = [
    "streamflow_clean", "obs_daily.csv", "obs_monthly.csv", "data/observations",
    "data/forcing", "data/validation", "__pycache__", "LIS_RST", "LIS_HIST",
    "daily_series_zone_scheme"
]


def sha256_16(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def allowed(src):
    if os.path.splitext(src)[1].lower() in FORBIDDEN_EXTS:
        return False
    low = src.lower()
    return not any(tok.lower() in low for tok in FORBIDDEN_TOKENS)


def copy_one(src, rel_dst, recs, cat):
    if not os.path.isfile(src) or not allowed(src):
        return
    dst = os.path.join(STAGE_DIR, rel_dst)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    recs.append({
        "archive_path": rel_dst,
        "category": cat,
        "source_rel_path": os.path.relpath(src, BASE_DIR),
        "size_bytes": os.path.getsize(dst),
        "sha256_16": sha256_16(dst),
    })


def copy_glob(pat, dst_dir, recs, cat):
    for fp in sorted(glob.glob(os.path.join(BASE_DIR, pat))):
        if os.path.isfile(fp):
            copy_one(fp, os.path.join(dst_dir, os.path.basename(fp)), recs, cat)


def main():
    if os.path.exists(STAGE_DIR):
        shutil.rmtree(STAGE_DIR)
    os.makedirs(STAGE_DIR, exist_ok=True)
    recs = []

    # 00_executive_summary & 01_reports
    for d in ["docs/H12_FINAL_HYDROLOGICAL_SYNTHESIS.md", "docs/H8_H12_HANDOFF.md"]:
        copy_one(os.path.join(BASE_DIR, d), f"00_executive_summary/{os.path.basename(d)}", recs, "executive_summary")
    for d in [
        "docs/H3_EVALUATION_PROTOCOL.md",
        "docs/H8_1_FLOODPLAIN_SENSITIVITY.md",
        "docs/H8_2_HYDRAULIC_CONFIGURATION.md",
        "docs/H8_3_SPINUP_AND_REFERENCE_RUNS.md",
        "docs/H9_MULTIYEAR_EVALUATION_2016_2020.md",
        "docs/H10_MULTICRITERIA_SELECTION.md",
        "docs/H11_TARGETED_SENSITIVITY.md",
        "docs/H12_FINAL_HYDROLOGICAL_SYNTHESIS.md",
    ]:
        copy_one(os.path.join(BASE_DIR, d), f"01_reports/{os.path.basename(d)}", recs, "report")

    # 02_reference_configuration
    copy_one(os.path.join(BASE_DIR, "docs/NOAHMP_HYMAP_REFERENCE_CONFIGURATION.md"),
             "02_reference_configuration/NOAHMP_HYMAP_REFERENCE_CONFIGURATION.md", recs, "reference_config")
    copy_one(os.path.join(BASE_DIR, "experiments/NorthMor/h8_3_multiyear_ref/templates/lis_h83_noahmp.config.template"),
             "02_reference_configuration/lis_h83_noahmp.config.template", recs, "reference_config")

    # 03_figures_main (curated F01..F12, PNG 300 dpi + PDF)
    copy_glob("experiments/NorthMor/h12_final/figures_main/*.png", "03_figures_main", recs, "figure_main")
    copy_glob("experiments/NorthMor/h12_final/figures_main/*.pdf", "03_figures_main", recs, "figure_main")

    # 03_figures_supplementary (FS01..FS04 + archive H8.2/H9/H10)
    copy_glob("experiments/NorthMor/h12_final/figures_supplementary/*.png", "03_figures_supplementary/curated", recs, "figure_supp")
    copy_glob("experiments/NorthMor/h12_final/figures_supplementary/*.pdf", "03_figures_supplementary/curated", recs, "figure_supp")
    copy_glob("experiments/NorthMor/h8_2_hydraulics/figures/*.png", "03_figures_supplementary/h8_2", recs, "figure_supp")
    copy_glob("experiments/NorthMor/h8_2_hydraulics/figures/*.pdf", "03_figures_supplementary/h8_2", recs, "figure_supp")
    copy_glob("experiments/NorthMor/h9_multiyear/figures/*.png", "03_figures_supplementary/h9_simgm", recs, "figure_supp")
    copy_glob("experiments/NorthMor/h10_multicriteria/figures/*.png", "03_figures_supplementary/h10_explo2018", recs, "figure_supp")
    copy_glob("experiments/NorthMor/h9_multiyear/figures_4schemes_2016_2020/*.png", "03_figures_supplementary/h9_4schemes", recs, "figure_supp")

    # 04_tables (definitive 2016-2020 + spin-up gates + registries)
    copy_glob("experiments/NorthMor/h12_final/tables/*.csv", "04_tables/h12_final_exploitation", recs, "tables_h12")
    copy_glob("experiments/NorthMor/h9_multiyear/tables_4schemes_2016_2020/*.csv", "04_tables/h9_4schemes_2016_2020", recs, "tables_h9_4s")
    copy_glob("experiments/NorthMor/h9_multiyear/tables/*.csv", "04_tables/h9_precip_and_simgm", recs, "tables_h9")
    copy_glob("experiments/NorthMor/h10_multicriteria/tables/*.csv", "04_tables/h10_multicriteria", recs, "tables_h10")
    copy_glob("experiments/NorthMor/h8_2_hydraulics/tables/*.csv", "04_tables/h8_2_hydraulics", recs, "tables_h8_2")
    copy_glob("experiments/NorthMor/h8_3_multiyear_ref/tables/*.csv", "04_tables/h8_3_spinup", recs, "tables_h8_3")
    for s in ["R2_SIMTOP", "R3_SCHAAKE96", "R4_BATS"]:
        copy_one(
            os.path.join(BASE_DIR, f"experiments/NorthMor/h8_3_multiyear_ref/SPINUP_{s}_2005_2015/validated/SPINUP_GATE_SUMMARY.json"),
            f"04_tables/h8_3_spinup_gates/SPINUP_GATE_SUMMARY_{s}.json",
            recs,
            "spinup_gate",
        )
    copy_one(os.path.join(BASE_DIR, "experiments/NorthMor/h8_3_multiyear_ref/h83_job_registry.csv"),
             "04_tables/h8_3_spinup/h83_job_registry.csv", recs, "registry")
    copy_one(os.path.join(BASE_DIR, "experiments/NorthMor/h8_3_multiyear_ref/h83_job_registry.json"),
             "04_tables/h8_3_spinup/h83_job_registry.json", recs, "registry")
    copy_one(os.path.join(BASE_DIR, "experiments/NorthMor/h8_3_multiyear_ref/h83_routing_job_ids.json"),
             "04_tables/h8_3_spinup/h83_routing_job_ids.json", recs, "registry")

    # 05_configs_and_jobs
    copy_glob("experiments/NorthMor/h8_2_hydraulics/configs/*.config", "05_configs_and_jobs/h8_2_configs", recs, "config")
    copy_glob("experiments/NorthMor/h8_2_hydraulics/jobs/*.sh", "05_configs_and_jobs/h8_2_jobs", recs, "job")
    copy_glob("experiments/NorthMor/h8_3_multiyear_ref/routing/configs/*.config", "05_configs_and_jobs/h8_3_routing_configs", recs, "config")
    copy_glob("experiments/NorthMor/h8_3_multiyear_ref/routing/jobs/*.sh", "05_configs_and_jobs/h8_3_routing_jobs", recs, "job")
    copy_one(os.path.join(BASE_DIR, "experiments/NorthMor/h12_final/scripts/run_h9_h12_final.slurm"),
             "05_configs_and_jobs/h12_final/run_h9_h12_final.slurm", recs, "job")
    for s in ["R2_SIMTOP", "R3_SCHAAKE96", "R4_BATS"]:
        copy_one(os.path.join(BASE_DIR, f"experiments/NorthMor/h8_3_multiyear_ref/SPINUP_{s}_2005_2015/generated/configs/lis_{s}_spinup_2005.config"),
                 f"05_configs_and_jobs/h8_3_noahmp/lis_{s}_spinup_2005.config", recs, "config")
        copy_one(os.path.join(BASE_DIR, f"experiments/NorthMor/h8_3_multiyear_ref/OPL_{s}_2016_2020/generated/configs/lis_{s}_opl_2016.config"),
                 f"05_configs_and_jobs/h8_3_noahmp/lis_{s}_opl_2016.config", recs, "config")
        copy_one(os.path.join(BASE_DIR, f"experiments/NorthMor/h8_3_multiyear_ref/SPINUP_{s}_2005_2015/generated/jobs/job_{s}_spinup_2005.sh"),
                 f"05_configs_and_jobs/h8_3_noahmp/job_{s}_spinup_2005.sh", recs, "job")
        copy_one(os.path.join(BASE_DIR, f"experiments/NorthMor/h8_3_multiyear_ref/SPINUP_{s}_2005_2015/generated/jobs/job_{s}_spinup_gate.sh"),
                 f"05_configs_and_jobs/h8_3_noahmp/job_{s}_spinup_gate.sh", recs, "job")

    # 06_scripts
    for scr in [
        "experiments/NorthMor/h8_2_hydraulics/scripts/h8_2_ab_provenance_and_cells.py",
        "experiments/NorthMor/h8_2_hydraulics/scripts/h8_2_cde_evaluate.py",
        "experiments/NorthMor/h8_2_hydraulics/scripts/h8_2_restart_balance.py",
        "experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py",
        "experiments/NorthMor/h8_3_multiyear_ref/scripts/validate_h83_year.py",
        "experiments/NorthMor/h8_3_multiyear_ref/scripts/validate_h83_spinup.py",
        "experiments/NorthMor/h8_3_multiyear_ref/scripts/h8_3_prepare_routing.py",
        "experiments/NorthMor/h9_multiyear/scripts/h9_multiyear_analysis.py",
        "experiments/NorthMor/h9_multiyear/scripts/h9_surface_4schemes.py",
        "experiments/NorthMor/h9_multiyear/scripts/h9_hydrometry_4schemes.py",
        "experiments/NorthMor/h10_multicriteria/scripts/h10_multicriteria_pareto.py",
        "experiments/NorthMor/h10_multicriteria/scripts/h10_final_4schemes_2016_2020.py",
        "experiments/NorthMor/h12_final/scripts/h9_h12_final_exploitation.py",
        "experiments/NorthMor/h12_final/scripts/build_multiyear_final_zip.py",
    ]:
        copy_one(os.path.join(BASE_DIR, scr), f"06_scripts/{os.path.basename(scr)}", recs, "script")

    # 07_paper_and_logs
    for d in [
        "docs/PAPER_HYDROLOGY_OUTLINE.md",
        "docs/H8_H12_PROGRESS_LOG.md",
        "docs/RUNS.md",
        "docs/CHANGELOG.md",
    ]:
        copy_one(os.path.join(BASE_DIR, d), f"07_paper_and_logs/{os.path.basename(d)}", recs, "paper_and_logs")

    # MANIFEST.csv
    with open(os.path.join(STAGE_DIR, "MANIFEST.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["archive_path", "category", "source_rel_path", "size_bytes", "sha256_16"])
        w.writeheader()
        w.writerows(sorted(recs, key=lambda r: r["archive_path"]))

    # README.md
    with open(os.path.join(STAGE_DIR, "README.md"), "w") as f:
        f.write(
            f"# NoahMP_HyMAP_Multiyear_2016_2020_Final.zip\n\n"
            f"**Date d'assemblage :** 5 décembre 2026 | **Contenu :** {len(recs)} fichiers + `MANIFEST.csv` + `README.md`.\n\n"
            f"## Statut scientifique définitif (H8.3–H12 CLÔTURÉ)\n"
            f"- **H8.3 (TERMINÉ & VALIDÉ) :** `61 / 61` jobs SLURM `COMPLETED` (`ExitCode 0:0`), spin-ups `2005–2015` des 4 schémas Noah-MP (`SIMGM`, `SIMTOP`, `Schaake96`, `BATS`), `3 / 3` portes scientifiques `PASS` (`04_tables/h8_3_spinup_gates/`), continuité `2015→2016` vérifiée, productions `2016–2020`, remappage `2015–2020`, 8 routages harmonisés (`coldstart 2015-01-01` : `HyMAP-2 linres=0` & `HyMAP-3 kinematic FP1`).\n"
            f"- **H9 (TERMINÉ 2016–2020, 4 schémas) :** bilans hydriques instantanés + preuve `float32 WA` sous `SIMGM`, composantes ET, évaluation indépendante (`GLEAM v4.3a`, `WaPOR v3` `2018–2020`, `SMAP` D8 9 km, `ESA CCI v08.1`, `ASCAT SWI_005`, `GRACE/FO`), hydrométrie 10 stations ABH, 20 crues majeures isolées, étiages `JJAS`/`JJA`/`Q95`, récessions appariées, FDC.\n"
            f"- **H10 (TERMINÉ 2016–2020) :** front de Pareto 5 ans invariant `{{SIMTOP, Schaake96, BATS}}` + robustesse sur 32 combinaisons (**`BATS` domine `SIMTOP` hors `2018`** ; fréquences `Schaake96 32/32`, `BATS 31/32`, `SIMTOP 22/32`, `SIMGM 13/32`). Recommandation : binôme complémentaire **`BATS` + `Schaake96`** (`SIMTOP` compromis volumique 5 ans ; `SIMGM` archive historique DA) sous **`HyMAP-2 linres=0`**.\n"
            f"- **H11 (TERMINÉ) :** sensibilités résiduelles hiérarchisées `P0`/`P1`/`P2` + protocole de qualification `HyMAP-3 Faster` (non installé).\n"
            f"- **H12 (TERMINÉ) :** synthèse générale avec réponses structurées aux **12 questions scientifiques** + registre des hypothèses + plan d'article détaillé et abstract provisoire en anglais + 12 figures principales (`F01`–`F12`, PNG 300 dpi + PDF) et figures supplémentaires (`FS01`–`FS04`).\n\n"
            f"## Exclusions de conformité vérifiées\n"
            f"Aucune donnée hydrométrique brute protégée ABH, aucun forçage brut, aucun fichier NetCDF/HDF5/GeoTIFF/GRIB, aucun restart, aucun binaire compilé, aucun cache `__pycache__`.\n"
        )

    if os.path.exists(ZIP_PATH):
        os.remove(ZIP_PATH)
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for root, _, files in os.walk(STAGE_DIR):
            for fn in sorted(files):
                full = os.path.join(root, fn)
                zf.write(full, os.path.relpath(full, STAGE_DIR))

    with zipfile.ZipFile(ZIP_PATH, "r") as zf:
        assert zf.testzip() is None, "ZIP corrompu!"
        names = zf.namelist()
        for nm in names:
            assert os.path.splitext(nm)[1].lower() not in FORBIDDEN_EXTS, f"Extension interdite: {nm}"
            assert not any(t.lower() in nm.lower() for t in FORBIDDEN_TOKENS), f"Token interdit: {nm}"
    print(f"[OK] Archive creee et verifiee: {ZIP_PATH} ({len(names)} fichiers, {os.path.getsize(ZIP_PATH)/1e6:.2f} MB, testzip=OK)")


if __name__ == "__main__":
    main()
