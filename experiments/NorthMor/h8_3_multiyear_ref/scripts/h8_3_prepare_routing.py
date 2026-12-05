#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
H8.3 — Preparation du routage pluriannuel commun (2015 = mise en regime hydraulique, 2016-2020 = evaluation)
pour les 4 schemas Noah-MP (SIMGM, SIMTOP, Schaake96, BATS) et 2 routeurs :
  - HyMAP-2 linres=0 (reference hydrometrique provisoire)
  - HyMAP-3 kinematic FP1 + LDT original (reference technique comparative)
Aucun parametre hydraulique modifie. Tous les routages repartent en coldstart au 2015-01-01 (initialisation
identique pour les 4 schemas ; AUCUN ancien routage SIMGM reutilise).

Sous-commandes :
  remap   : remappage conservatif 121x181 -> 120x180 des Qs/Qsb (2015-01-02 .. 2021-01-01 + fichier frontiere 20210102)
            + audit (nombre de fichiers, dates continues, NaN, unites, volumes domaine vs masque HyMAP)
  configs : generation de 8 configs LIS + 8 jobs SLURM (16 MPI) dans experiments/NorthMor/h8_3_multiyear_ref/routing/
  submit  : soumission --dependency=afterok (remap apres les 3 productions op_2020 ; routages apres remap)
"""
import argparse, glob, os, re, shutil, subprocess, sys, time, json
import multiprocessing as mp
import numpy as np
import pandas as pd
import netCDF4 as nc

BASE = "/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco"
os.chdir(BASE)
H83 = "experiments/NorthMor/h8_3_multiyear_ref"
ROUT = f"{H83}/routing"
REMAP_ROOT = "experiments/NorthMor/routing/runoff_remap_180x120"
LDT_RAW = "experiments/NorthMor/routing/ldt_hymap/lis_input.d01.nc"
LDT_HYMAP = "experiments/NorthMor/routing/ldt_hymap/lis_input_corrigee.d01.nc"
PY = "/home/mohammad.elaabaribao/.conda/envs/postproc_env/bin/python"

SCHEMES = {
    "SIMGM": [
        "experiments/NorthMor/SPINUP/SPINUP_OPL/output/2015/SURFACEMODEL",
        "experiments/NorthMor/matrix_2016_2020/OPL_noirr_2016_2020/output",
    ],
    "SIMTOP": [f"{H83}/SPINUP_R2_SIMTOP_2005_2015/output/2015/SURFACEMODEL", f"{H83}/OPL_R2_SIMTOP_2016_2020/output"],
    "SCHAAKE96": [f"{H83}/SPINUP_R3_SCHAAKE96_2005_2015/output/2015/SURFACEMODEL", f"{H83}/OPL_R3_SCHAAKE96_2016_2020/output"],
    "BATS": [f"{H83}/SPINUP_R4_BATS_2005_2015/output/2015/SURFACEMODEL", f"{H83}/OPL_R4_BATS_2016_2020/output"],
}
OP20_JOBIDS = {}  # filled from registry


def src_files(scheme):
    files = []
    for root in SCHEMES[scheme]:
        files += glob.glob(os.path.join(root, "**", "LIS_HIST_*.d01.nc"), recursive=True)
    out = {}
    for f in files:
        m = re.search(r"LIS_HIST_(\d{8})\d{4}\.d01\.nc", f)
        if not m:
            continue
        d = m.group(1)
        if "20150102" <= d <= "20210101":
            if d in out:
                raise RuntimeError(f"Fichier source duplique pour {scheme} {d}: {out[d]} et {f}")
            out[d] = f
    return out


def _tgt_grid():
    with nc.Dataset(LDT_RAW) as ds:
        return ds["lat"][:].astype(np.float32), ds["lon"][:].astype(np.float32)


def remap_one(args):
    scheme, d, src, dst_base = args
    dst_dir = os.path.join(dst_base, d[:6])
    os.makedirs(dst_dir, exist_ok=True)
    dst = os.path.join(dst_dir, f"LIS_HIST_{d}0000.d01.nc")
    with nc.Dataset(src) as ds:
        qs = np.squeeze(ds["Qs_tavg"][:].filled(np.nan)).astype(np.float64)
        qsb = np.squeeze(ds["Qsb_tavg"][:].filled(np.nan)).astype(np.float64)
        tunits = ds["time"].units
        tval = float(ds["time"][0])
    stat = {"scheme": scheme, "date": d, "n_nan_src": int(np.isnan(qs).sum() + np.isnan(qsb).sum()),
            "n_neg_src": int((qs < 0).sum() + (qsb < 0).sum())}
    qs = np.where(np.isfinite(qs) & (qs >= 0), qs, 0.0)
    qsb = np.where(np.isfinite(qsb) & (qsb >= 0), qsb, 0.0)
    f4 = lambda a: 0.25 * (a[:-1, :-1] + a[:-1, 1:] + a[1:, :-1] + a[1:, 1:])
    qs_t, qsb_t = f4(qs), f4(qsb)
    tlat, tlon = _tgt_grid()
    tmp = dst + ".tmp"
    with nc.Dataset(tmp, "w", format="NETCDF4_CLASSIC") as o:
        o.createDimension("east_west", 180); o.createDimension("north_south", 120); o.createDimension("time", 1)
        v = o.createVariable("lat", "f4", ("north_south", "east_west")); v.units = "degrees_north"; v[:] = tlat
        v = o.createVariable("lon", "f4", ("north_south", "east_west")); v.units = "degrees_east"; v[:] = tlon
        v = o.createVariable("time", "f4", ("time",)); v.units = tunits; v[:] = tval
        for name, arr, ln in [("Qs_tavg", qs_t, "surface runoff"), ("Qsb_tavg", qsb_t, "subsurface runoff amount")]:
            v = o.createVariable(name, "f4", ("north_south", "east_west"), fill_value=-9999.0)
            v.units = "kg m-2 s-1"; v.long_name = ln; v[:] = arr.astype(np.float32)
        o.title = "H8.3 conservative-style 4-corner remap 121x181 -> 120x180 (offline HyMAP)"
        o.MAP_PROJECTION = "EQUIDISTANT CYLINDRICAL"
        o.SOUTH_WEST_CORNER_LAT = np.float32(30.025); o.SOUTH_WEST_CORNER_LON = np.float32(-9.975)
        o.DX = np.float32(0.05); o.DY = np.float32(0.05)
    os.replace(tmp, dst)
    stat["Qs_mean_src"] = float(np.mean(qs)); stat["Qsb_mean_src"] = float(np.mean(qsb))
    stat["Qs_mean_dst"] = float(np.mean(qs_t)); stat["Qsb_mean_dst"] = float(np.mean(qsb_t))
    return stat


def cmd_remap(args):
    all_stats = []
    for sch in SCHEMES:
        files = src_files(sch)
        expected = pd.date_range("2015-01-02", "2021-01-01", freq="D").strftime("%Y%m%d")
        missing = [d for d in expected if d not in files]
        if missing:
            raise RuntimeError(f"{sch}: {len(missing)} fichiers sources manquants, ex. {missing[:5]}")
        dst_base = os.path.join(REMAP_ROOT, f"H83_{sch}", "SURFACEMODEL")
        os.makedirs(dst_base, exist_ok=True)
        t0 = time.time()
        with mp.Pool(16) as pool:
            st = pool.map(remap_one, [(sch, d, files[d], dst_base) for d in expected], chunksize=8)
        # frontiere terminale (comme dans le remap historique)
        b0 = os.path.join(dst_base, "202101", "LIS_HIST_202101010000.d01.nc")
        b1 = os.path.join(dst_base, "202101", "LIS_HIST_202101020000.d01.nc")
        shutil.copyfile(b0, b1)
        all_stats += st
        print(f"[REMAP] {sch}: {len(st)} fichiers en {time.time()-t0:.0f}s", flush=True)
    df = pd.DataFrame(all_stats)
    df["year"] = df["date"].str[:4].astype(int)
    agg = df.groupby(["scheme", "year"]).agg(n_files=("date", "count"), n_nan_src=("n_nan_src", "sum"), n_neg_src=("n_neg_src", "sum"),
                                              Qs_src=("Qs_mean_src", "mean"), Qsb_src=("Qsb_mean_src", "mean"),
                                              Qs_dst=("Qs_mean_dst", "mean"), Qsb_dst=("Qsb_mean_dst", "mean")).reset_index()
    agg["ratio_Qtot_dst_over_src"] = ((agg["Qs_dst"] + agg["Qsb_dst"]) / (agg["Qs_src"] + agg["Qsb_src"])).round(4)
    for c in ["Qs_src", "Qsb_src", "Qs_dst", "Qsb_dst"]:
        agg[c + "_mm_yr"] = (agg[c] * 86400 * 365.25).round(2)
    os.makedirs(f"{H83}/tables", exist_ok=True)
    agg.to_csv(f"{H83}/tables/H8_3_remap_audit_2015_2020.csv", index=False)
    print(agg.to_string(index=False))
    bad = agg[(agg["ratio_Qtot_dst_over_src"] - 1).abs() > 0.05]
    if len(bad) or (agg["n_nan_src"] > 0).any():
        print("[WARN] Ecarts de volume >5% ou NaN source: voir table d'audit", flush=True)


def make_configs():
    os.makedirs(f"{ROUT}/configs", exist_ok=True); os.makedirs(f"{ROUT}/jobs", exist_ok=True); os.makedirs(f"{ROUT}/logs", exist_ok=True)
    t2 = open("experiments/NorthMor/routing/configs/lis_hymap2_opl_2016_2020_linres0.config").read()
    t3 = open("experiments/NorthMor/routing/configs/lis_hymap3_noahmp_r2_simtop.config").read()
    jobs = []
    for router, tmpl, runoff_src in [("HYMAP2L0", t2, "HYMAP2"), ("HYMAP3FP1", t3, "HYMAP3")]:
        for sch in SCHEMES:
            tag = f"h83_{router}_{sch}"
            c = tmpl
            c = re.sub(r"Starting year:\s+\d+", "Starting year:                          2015", c)
            c = re.sub(r"Ending year:\s+\d+", "Ending year:                            2021", c)
            c = re.sub(r"Output directory:\s+\".*\"", f'Output directory:                       "experiments/NorthMor/routing/output/{tag}"', c)
            c = re.sub(r"Diagnostic output file:\s+\".*\"", f'Diagnostic output file:                 "{ROUT}/logs/lislog_{tag}"', c)
            c = re.sub(r"LIS runoff output directory:\s+\".*\"", f'LIS runoff output directory:            "{REMAP_ROOT}/H83_{sch}"', c)
            c = re.sub(r"# LIS config.*|# LIS configuration.*", f"# H8.3 common multiyear routing {tag} (coldstart 2015-01-01, eval 2016-2020)", c, count=1)
            assert "coldstart" in c and f"H83_{sch}" in c
            cfg = f"{ROUT}/configs/lis_{tag}.config"
            open(cfg, "w").write(c)
            job = f"{ROUT}/jobs/run_{tag}.sh"
            open(job, "w").write(f"""#!/bin/bash
#SBATCH --job-name={tag[:20]}
#SBATCH --account=empowermed-ahl6xm8o7mg-DEFAULT-CPU
#SBATCH --nodes=1
#SBATCH --ntasks=16
#SBATCH --cpus-per-task=1
#SBATCH --time=06:00:00
#SBATCH --chdir={BASE}
#SBATCH --output={ROUT}/logs/slurm_{tag}_%j.out
#SBATCH --error={ROUT}/logs/slurm_{tag}_%j.err
set -eo pipefail
cd {BASE}
source arch/arch_toubkal.env
set -u
export OMP_NUM_THREADS=1
mkdir -p experiments/NorthMor/routing/output/{tag}
# anti-ecrasement : refuse de relancer si le restart final existe deja
if [ -f experiments/NorthMor/routing/output/{tag}/ROUTING/202101/LIS_HIST_202101010000.d01.nc ]; then echo "[SKIP] deja complet"; exit 0; fi
/usr/bin/time -v mpirun -np 16 ./src/lisf/lis/LIS -f "{cfg}"
""")
            os.chmod(job, 0o755)
            jobs.append((tag, job))
    return jobs


def cmd_submit(args):
    reg = json.load(open(f"{H83}/h83_job_registry.json"))
    op20 = [e["job_id"] for e in reg["entries"] if e["step"] == "2020" and e["phase"] == "opl"]
    # derniers soumis par schema
    last = {}
    for e in reg["entries"]:
        if e["phase"] == "opl" and e["step"] == "2020":
            last[e["scheme"]] = e["job_id"]
    deps = ":".join(last.values())
    assert len(last) == 3, f"Chaines H8.3 incompletes dans le registre: {last}"
    remap_job = f"{ROUT}/jobs/run_remap_all.sh"
    os.makedirs(f"{ROUT}/jobs", exist_ok=True)
    open(remap_job, "w").write(f"""#!/bin/bash
#SBATCH --job-name=h83_remap
#SBATCH --account=empowermed-ahl6xm8o7mg-DEFAULT-CPU
#SBATCH --nodes=1
#SBATCH --ntasks=16
#SBATCH --time=04:00:00
#SBATCH --chdir={BASE}
#SBATCH --output={ROUT}/logs/slurm_remap_%j.out
#SBATCH --error={ROUT}/logs/slurm_remap_%j.err
set -eo pipefail
cd {BASE}
{PY} {H83}/scripts/h8_3_prepare_routing.py remap
""")
    jobs = make_configs()
    out = subprocess.check_output(["sbatch", "--parsable", "--kill-on-invalid-dep=yes", f"--dependency=afterok:{deps}", remap_job], text=True).strip()
    rid = out.split(";")[0]
    print(f"[SUBMITTED] remap job {rid} dep=afterok:{deps}")
    ids = {"remap": rid}
    for tag, job in jobs:
        jid = subprocess.check_output(["sbatch", "--parsable", "--kill-on-invalid-dep=yes", f"--dependency=afterok:{rid}", job], text=True).strip().split(";")[0]
        ids[tag] = jid
        print(f"[SUBMITTED] {tag} -> {jid} dep=afterok:{rid}")
    json.dump(ids, open(f"{H83}/h83_routing_job_ids.json", "w"), indent=2)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["remap", "configs", "submit"])
    a = ap.parse_args()
    if a.cmd == "remap":
        cmd_remap(a)
    elif a.cmd == "configs":
        for t, j in make_configs():
            print("[GENERATED]", j)
    else:
        cmd_submit(a)
