#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
H12 — Construction et verification integrale de l'archive consolidee finale :
  NoahMP_HyMAP_H8_H12_Final_Evaluation.zip

Arborescence exacte 14 dossiers + MANIFEST.csv + README.md.
Exclusions strictes verifiees automatiquement :
  - AUCUN fichier NetCDF (.nc, .nc4), HDF5 (.h5), GeoTIFF (.tif), GRIB, binaire (.bin)
  - AUCUN restart, binaire compile, cache (__pycache__), fichier temporaire
  - AUCUNE donnee hydrometrique ABH brute/nettoyee ni donnee meteo restreinte
"""

import os
import csv
import glob
import shutil
import zipfile
import hashlib

BASE_DIR = "/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco"
STAGE_DIR = os.path.join(BASE_DIR, "experiments/NorthMor/h12_final/zip_staging")
ZIP_PATH = os.path.join(BASE_DIR, "NoahMP_HyMAP_H8_H12_Final_Evaluation.zip")

FORBIDDEN_EXTS = {
    ".nc", ".nc4", ".hdf", ".h5", ".he5", ".tif", ".tiff", ".grb", ".grib", ".grib2",
    ".bin", ".exe", ".o", ".mod", ".a", ".so", ".pyc", ".pyo", ".xlsx", ".xls", ".zip", ".tar", ".gz"
}
FORBIDDEN_PATH_TOKENS = [
    "streamflow_clean", "obs_daily.csv", "obs_monthly.csv", "data/observations",
    "data/forcing", "data/validation", "__pycache__", "LIS_RST", "LIS_HIST"
]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:16]


def is_allowed(src_path):
    ext = os.path.splitext(src_path)[1].lower()
    if ext in FORBIDDEN_EXTS:
        return False
    low = src_path.lower()
    for tok in FORBIDDEN_PATH_TOKENS:
        if tok.lower() in low:
            return False
    return True


def stage_copy(src, rel_dst, records, category):
    if not os.path.exists(src) or not os.path.isfile(src):
        return
    if not is_allowed(src):
        print(f"  [SKIP-FORBIDDEN] {src}")
        return
    dst = os.path.join(STAGE_DIR, rel_dst)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copy2(src, dst)
    records.append({
        "archive_path": rel_dst,
        "category": category,
        "source_rel_path": os.path.relpath(src, BASE_DIR),
        "size_bytes": os.path.getsize(dst),
        "sha256_16": sha256_file(dst),
    })


def stage_glob(pattern, dst_folder, records, category):
    for fp in sorted(glob.glob(os.path.join(BASE_DIR, pattern))):
        if os.path.isfile(fp):
            stage_copy(fp, os.path.join(dst_folder, os.path.basename(fp)), records, category)


def main():
    if os.path.exists(STAGE_DIR):
        shutil.rmtree(STAGE_DIR)
    os.makedirs(STAGE_DIR, exist_ok=True)

    dirs = [
        "00_executive_summary",
        "01_reports",
        "02_reference_configuration",
        "03_figures_main",
        "04_figures_supplementary",
        "05_tables_hydraulics_h8_2",
        "06_tables_spinup_h8_3",
        "07_tables_multiyear_h9",
        "08_tables_multicriteria_h10",
        "09_tables_sensitivity_h11",
        "10_configs_and_jobs",
        "11_scripts",
        "12_paper_and_augusto_note",
        "13_notes_and_open_questions",
    ]
    for d in dirs:
        os.makedirs(os.path.join(STAGE_DIR, d), exist_ok=True)

    records = []

    # 00_executive_summary
    stage_copy(os.path.join(BASE_DIR, "docs/H12_FINAL_HYDROLOGICAL_SYNTHESIS.md"),
               "00_executive_summary/H12_FINAL_HYDROLOGICAL_SYNTHESIS.md", records, "executive_summary")
    stage_copy(os.path.join(BASE_DIR, "docs/H8_H12_HANDOFF.md"),
               "00_executive_summary/H8_H12_HANDOFF.md", records, "executive_summary")

    # 01_reports
    for doc in [
        "docs/H8_1_FLOODPLAIN_SENSITIVITY.md",
        "docs/H8_2_HYDRAULIC_CONFIGURATION.md",
        "docs/H8_3_SPINUP_AND_REFERENCE_RUNS.md",
        "docs/H9_MULTIYEAR_EVALUATION_2016_2020.md",
        "docs/H10_MULTICRITERIA_SELECTION.md",
        "docs/H11_TARGETED_SENSITIVITY.md",
        "docs/H12_FINAL_HYDROLOGICAL_SYNTHESIS.md",
    ]:
        stage_copy(os.path.join(BASE_DIR, doc), f"01_reports/{os.path.basename(doc)}", records, "report")

    # 02_reference_configuration
    stage_copy(os.path.join(BASE_DIR, "docs/NOAHMP_HYMAP_REFERENCE_CONFIGURATION.md"),
               "02_reference_configuration/NOAHMP_HYMAP_REFERENCE_CONFIGURATION.md", records, "reference_config")
    stage_copy(os.path.join(BASE_DIR, "experiments/NorthMor/h8_3_multiyear_ref/templates/lis_h83_noahmp.config.template"),
               "02_reference_configuration/lis_h83_noahmp.config.template", records, "reference_config")

    # 03_figures_main (curated main figures: PNG + PDF)
    main_figs = [
        ("experiments/NorthMor/h9_multiyear/figures/H9_fig1_precip_interannual_2016_2020", "Fig01_H9_precip_interannual_2016_2020"),
        ("experiments/NorthMor/h8_2_hydraulics/figures/H8_2_fig1_ldt_parameter_maps", "Fig02_H82_ldt_parameter_maps"),
        ("experiments/NorthMor/h8_2_hydraulics/figures/H8_2_fig2_longitudinal_profiles_and_distributions", "Fig03_H82_longitudinal_profiles"),
        ("experiments/NorthMor/h8_2_hydraulics/figures/H8_2_fig3_channel_floodplain_5cells", "Fig04_H82_five_cells_H2_vs_H3"),
        ("experiments/NorthMor/h8_2_hydraulics/figures/H8_2_fig4_hydrographs_hydraulic_configs_2018", "Fig05_H82_hydrographs_variants"),
        ("experiments/NorthMor/h8_2_hydraulics/figures/H8_2_fig6_hydraulic_scorecard_2018", "Fig06_H82_hydraulic_scorecard"),
        ("experiments/NorthMor/h9_multiyear/figures/H9_fig2_multivariable_2016_2020_simgm", "Fig07_H9_multivariable_2016_2020"),
        ("experiments/NorthMor/h9_multiyear/figures/H9_fig3_hydrographs_2016_2020_simgm", "Fig08_H9_hydrographs_2016_2020"),
        ("experiments/NorthMor/h9_multiyear/figures/H9_fig4_temporal_robustness_2016_2020", "Fig09_H9_temporal_robustness"),
        ("experiments/NorthMor/h10_multicriteria/figures/H10_fig1_pareto_tradeoffs_multi_router", "Fig10_H10_pareto_tradeoffs"),
    ]
    for src_stem, dst_stem in main_figs:
        for ext in [".png", ".pdf"]:
            stage_copy(os.path.join(BASE_DIR, src_stem + ext), f"03_figures_main/{dst_stem}{ext}", records, "figure_main")

    # 04_figures_supplementary
    supp_figs = [
        ("experiments/NorthMor/h8_2_hydraulics/figures/H8_2_fig5_stocks_retention_comparison_2018", "FigS01_H82_stocks_retention"),
        ("experiments/NorthMor/h8_1_floodplain/figures/H8_1_F1_hydrographs_fp0_fp1_8stations", "FigS02_H81_fp0_vs_fp1_hydrographs"),
        ("experiments/NorthMor/h8_1_floodplain/figures/H8_1_F3_hydraulic_stocks_evolution_2018", "FigS03_H81_fp0_vs_fp1_stocks"),
        ("experiments/NorthMor/h4_h7_evaluation/revision/figures/H5/H5_fig1_et_maps_and_bias_gleam_010_2018", "FigS04_H5rev_et_bias_2018"),
        ("experiments/NorthMor/h4_h7_evaluation/revision/figures/H5/H5_fig3_soil_moisture_profile_and_smap_2018", "FigS05_H5rev_smap_d8_2018"),
    ]
    for src_stem, dst_stem in supp_figs:
        for ext in [".png", ".pdf"]:
            stage_copy(os.path.join(BASE_DIR, src_stem + ext), f"04_figures_supplementary/{dst_stem}{ext}", records, "figure_supp")

    # 05..09 tables
    stage_glob("experiments/NorthMor/h8_2_hydraulics/tables/*.csv", "05_tables_hydraulics_h8_2", records, "tables_h8_2")
    stage_glob("experiments/NorthMor/h8_3_multiyear_ref/tables/*.csv", "06_tables_spinup_h8_3", records, "tables_h8_3")
    stage_glob("experiments/NorthMor/h9_multiyear/tables/*.csv", "07_tables_multiyear_h9", records, "tables_h9")
    stage_glob("experiments/NorthMor/h10_multicriteria/tables/*.csv", "08_tables_multicriteria_h10", records, "tables_h10")
    stage_copy(os.path.join(BASE_DIR, "experiments/NorthMor/h4_h7_evaluation/revision/tables/H6_code_parameters_table.csv"),
               "09_tables_sensitivity_h11/H6_code_parameters_table.csv", records, "tables_h11")
    stage_copy(os.path.join(BASE_DIR, "experiments/NorthMor/h9_multiyear/tables/H9_1_precip_basins_2016_2020.csv"),
               "09_tables_sensitivity_h11/H11_1_precip_divergence_basins_2016_2020.csv", records, "tables_h11")

    # 10_configs_and_jobs
    stage_glob("experiments/NorthMor/h8_2_hydraulics/configs/*.config", "10_configs_and_jobs/h8_2_configs", records, "config")
    stage_glob("experiments/NorthMor/h8_2_hydraulics/jobs/*.sh", "10_configs_and_jobs/h8_2_jobs", records, "job")
    for sch in ["R2_SIMTOP", "R3_SCHAAKE96", "R4_BATS"]:
        stage_glob(f"experiments/NorthMor/h8_3_multiyear_ref/SPINUP_{sch}_2005_2015/generated/configs/*.config",
                   f"10_configs_and_jobs/h8_3_{sch}", records, "config")
        stage_glob(f"experiments/NorthMor/h8_3_multiyear_ref/SPINUP_{sch}_2005_2015/generated/jobs/*.sh",
                   f"10_configs_and_jobs/h8_3_{sch}", records, "job")

    # 11_scripts
    for scr in [
        "experiments/NorthMor/h8_2_hydraulics/scripts/h8_2_ab_provenance_and_cells.py",
        "experiments/NorthMor/h8_2_hydraulics/scripts/h8_2_cde_evaluate.py",
        "experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py",
        "experiments/NorthMor/h9_multiyear/scripts/h9_multiyear_analysis.py",
        "experiments/NorthMor/h10_multicriteria/scripts/h10_multicriteria_pareto.py",
        "experiments/NorthMor/h12_final/scripts/build_final_h8_h12_zip.py",
    ]:
        stage_copy(os.path.join(BASE_DIR, scr), f"11_scripts/{os.path.basename(scr)}", records, "script")

    # 12_paper_and_augusto_note
    stage_copy(os.path.join(BASE_DIR, "docs/PAPER_HYDROLOGY_OUTLINE.md"),
               "12_paper_and_augusto_note/PAPER_HYDROLOGY_OUTLINE.md", records, "paper_outline")
    stage_copy(os.path.join(BASE_DIR, "docs/AUGUSTO_HYMAP_TECHNICAL_NOTE.md"),
               "12_paper_and_augusto_note/AUGUSTO_HYMAP_TECHNICAL_NOTE.md", records, "augusto_note")

    # 13_notes_and_open_questions
    for doc in ["docs/H8_H12_PROGRESS_LOG.md", "docs/H8_H12_HANDOFF.md", "docs/RUNS.md", "docs/CHANGELOG.md"]:
        stage_copy(os.path.join(BASE_DIR, doc), f"13_notes_and_open_questions/{os.path.basename(doc)}", records, "notes")

    # Write MANIFEST.csv
    man_path = os.path.join(STAGE_DIR, "MANIFEST.csv")
    with open(man_path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["archive_path", "category", "source_rel_path", "size_bytes", "sha256_16"])
        w.writeheader()
        w.writerows(sorted(records, key=lambda r: r["archive_path"]))

    # Write README.md
    readme_txt = f"""# NoahMP_HyMAP_H8_H12_Final_Evaluation.zip

Archive scientifique consolidée des phases **H8.1 à H12** de l'évaluation hydrologique Noah-MP–HyMAP au Maroc (domaine NorthMor, branche `hydro-ref-hymap3`).

## Contenu ({len(records)} fichiers vérifiés + MANIFEST.csv + README.md)

- `00_executive_summary/` : Synthèse finale H12 et document de reprise H8–H12.
- `01_reports/` : Rapports complets H8.1, H8.2, H8.3, H9, H10, H11 et H12.
- `02_reference_configuration/` : Fiche de configuration Open-Loop de référence et template LISF.
- `03_figures_main/` : 10 figures principales sélectionnées (PNG 300 dpi + PDF).
- `04_figures_supplementary/` : Figures supplémentaires clés (H8.1, H8.2, H5 révisé).
- `05_tables_hydraulics_h8_2/` : Tables CSV de provenance LDT, diagnostic 5 mailles, bilans de masse, crues, étiages, récessions et classement.
- `06_tables_spinup_h8_3/` : Tables de convergence `SPINUP_OPL` et d'états actifs vs fantômes (`R1–R4`).
- `07_tables_multiyear_h9/` : Tables multi-annuelles 2016–2020 (IMERG/MSWEP/ERA5, GLEAM, WaPOR, SMAP D8, GRACE, 10 stations ABH).
- `08_tables_multicriteria_h10/` : Matrices multicritères multi-routeurs et dominance de Pareto.
- `09_tables_sensitivity_h11/` : Tables de support H11 (paramètres Fortran H6, divergence pluviométrique 2016–2020).
- `10_configs_and_jobs/` : Configurations LIS et scripts SLURM reproductibles (H8.2 & H8.3).
- `11_scripts/` : Scripts Python d'analyse, d'orchestration et d'assemblage.
- `12_paper_and_augusto_note/` : Plan d'article scientifique et note technique en anglais pour Augusto Getirana (non envoyée).
- `13_notes_and_open_questions/` : Journal d'avancement, handoff, registre `RUNS.md` et `CHANGELOG.md`.

## Garanties de conformité
- Zéro fichier NetCDF/HDF5/GeoTIFF/GRIB/binaire, zéro restart, zéro cache.
- Zéro donnée brute ou nettoyée ABH, zéro donnée météorologique restreinte.
"""
    with open(os.path.join(STAGE_DIR, "README.md"), "w") as f:
        f.write(readme_txt)

    # Build ZIP
    if os.path.exists(ZIP_PATH):
        os.remove(ZIP_PATH)
    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for root, _, files in os.walk(STAGE_DIR):
            for fn in sorted(files):
                full = os.path.join(root, fn)
                arc = os.path.relpath(full, STAGE_DIR)
                zf.write(full, arc)

    # Strict audit of resulting ZIP
    with zipfile.ZipFile(ZIP_PATH, "r") as zf:
        bad = zf.testzip()
        assert bad is None, f"Corrupt member in ZIP: {bad}"
        names = zf.namelist()
        for nm in names:
            ext = os.path.splitext(nm)[1].lower()
            assert ext not in FORBIDDEN_EXTS, f"FORBIDDEN EXT IN ZIP: {nm}"
            for tok in FORBIDDEN_PATH_TOKENS:
                assert tok.lower() not in nm.lower(), f"FORBIDDEN TOKEN IN ZIP: {nm}"
    sz_mb = os.path.getsize(ZIP_PATH) / (1024 * 1024)
    print(f"[OK] ZIP created & verified: {ZIP_PATH} ({len(names)} files, {sz_mb:.2f} MB, testzip=OK)")


if __name__ == "__main__":
    main()
