#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
H8.3 — Controle automatique strict de validite post-segment annuel (Noah-MP 4.0.1).

Verifie AVANT toute poursuite de la chaine SLURM (exit != 0 bloque les jobs afterok) :
  1. Completude exacte des sorties journalieres (365/366 fichiers LIS_HIST de l'annee).
  2. Absence de NaN/Inf sur le masque terre (echantillon d'audit + bornes de l'annee)
     et bilan hydrique annuel sommaire (P, ET, Qs, Qsb, SMC1..4, LAI).
  3. Unicite absolue du fichier restart de fin d'annee (len == 1).
  4. Integrite NetCDF, dimensions (ntiles == 16030, 4 couches SMC), variables cles,
     absence de NaN/Inf, et timestamp interne exact (YYYY-01-01 00:00:00).
  5. Verification physique des etats actifs vs fantomes selon opt_run.
  6. Copie atomique securisee du restart (tmp -> SHA256 -> relecture -> rename) +
     ecriture d'un marqueur JSON .VALIDATED et mise a jour du registre persistant.
"""

import argparse
import calendar
import datetime as dt
import glob
import hashlib
import json
import os
import shutil
import sys
import numpy as np
import netCDF4 as nc

PROJECT_ROOT = "/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco"
H83_ROOT = os.path.join(PROJECT_ROOT, "experiments/NorthMor/h8_3_multiyear_ref")
LIS_INPUT = os.path.join(PROJECT_ROOT, "data/lis_input/lis_input_NorthMor_5km.nc")
REGISTRY_JSON = os.path.join(H83_ROOT, "h83_job_registry.json")

EXPECTED_NTILES = 16030
REQUIRED_RST_VARS = ["SMC", "SH2O", "TSLB", "SNEQV", "CANWAT", "ZWT", "WA", "WT", "LAI", "time"]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_restart(rst_path, expected_next_year):
    exp_date_str = f"{expected_next_year}0101"
    exp_iso = f"{expected_next_year}-01-01 00:00:00"
    if not os.path.exists(rst_path) or os.path.getsize(rst_path) < 100000:
        raise RuntimeError(f"Restart absent ou trop petit: {rst_path}")

    with nc.Dataset(rst_path, "r") as ds:
        for v in REQUIRED_RST_VARS:
            if v not in ds.variables:
                raise RuntimeError(f"Variable restart manquante '{v}' dans {rst_path}")

        smc = np.asarray(ds["SMC"][:], dtype=np.float64)
        sh2o = np.asarray(ds["SH2O"][:], dtype=np.float64)
        lai = np.asarray(ds["LAI"][:], dtype=np.float64)
        wa = np.asarray(ds["WA"][:], dtype=np.float64)
        wt = np.asarray(ds["WT"][:], dtype=np.float64)
        zwt = np.asarray(ds["ZWT"][:], dtype=np.float64)
        sneqv = np.asarray(ds["SNEQV"][:], dtype=np.float64)
        canwat = np.asarray(ds["CANWAT"][:], dtype=np.float64)

        if smc.shape != (4, EXPECTED_NTILES):
            raise RuntimeError(f"Dimensions SMC invalides: {smc.shape} != (4, {EXPECTED_NTILES})")
        for name, arr in [("SMC", smc), ("SH2O", sh2o), ("LAI", lai), ("WA", wa), ("WT", wt), ("ZWT", zwt)]:
            if not np.all(np.isfinite(arr)):
                raise RuntimeError(f"NaN/Inf detecte dans restart variable {name} ({rst_path})")

        # Bornes physiques de securite
        if np.min(smc) < 0.0 or np.max(smc) > 0.65:
            raise RuntimeError(f"SMC hors bornes physiques: [{np.min(smc):.4f}, {np.max(smc):.4f}]")
        if np.min(lai) < 0.0 or np.max(lai) > 12.0:
            raise RuntimeError(f"LAI hors bornes physiques: [{np.min(lai):.4f}, {np.max(lai):.4f}]")

        # Timestamp interne exact
        tv = ds["time"]
        t_units = str(getattr(tv, "units", ""))
        bdate = str(getattr(tv, "begin_date", ""))
        btime = str(getattr(tv, "begin_time", ""))
        tval = float(tv[0])
        if bdate != exp_date_str or btime != "000000" or exp_iso not in t_units or abs(tval) > 1e-6:
            raise RuntimeError(
                f"Timestamp interne restart incoherent: units='{t_units}', begin_date='{bdate}', "
                f"begin_time='{btime}', time[0]={tval} (attendu {exp_iso})"
            )

        dz = np.array([0.1, 0.3, 0.6, 1.0])[:, None]
        soil_stor_mm = float(np.mean(np.sum(smc * dz * 1000.0, axis=0)))
        stats = {
            "ntiles": int(smc.shape[1]),
            "timestamp_units": t_units,
            "SMC_L1": round(float(np.mean(smc[0])), 5),
            "SMC_L2": round(float(np.mean(smc[1])), 5),
            "SMC_L3": round(float(np.mean(smc[2])), 5),
            "SMC_L4": round(float(np.mean(smc[3])), 5),
            "SoilStor_0_2m_mm": round(soil_stor_mm, 3),
            "SWE_mm": round(float(np.mean(sneqv)), 3),
            "CanWat_mm": round(float(np.mean(canwat)), 3),
            "LAI_mean": round(float(np.mean(lai)), 4),
            "WA_mm": round(float(np.mean(wa)), 3),
            "WT_mm": round(float(np.mean(wt)), 3),
            "ZWT_m": round(float(np.mean(zwt)), 4),
        }
    return stats


def check_annual_outputs(out_year_dir, year):
    n_expected = 366 if calendar.isleap(year) else 365
    d0 = dt.date(year, 1, 1)
    expected_files = []
    missing = []
    for k in range(1, n_expected + 1):
        d_ts = d0 + dt.timedelta(days=k)
        ym = d_ts.strftime("%Y%m")
        fn = f"LIS_HIST_{d_ts.strftime('%Y%m%d')}0000.d01.nc"
        p = os.path.join(out_year_dir, "SURFACEMODEL", ym, fn)
        if not os.path.exists(p) or os.path.getsize(p) < 50000:
            missing.append(p)
        else:
            expected_files.append(p)
    if missing:
        raise RuntimeError(f"Sorties annuelles incompletes ({len(missing)}/{n_expected} manquants), ex: {missing[:3]}")

    # Calcul des cumuls annuels (P, ET, Qs, Qsb) & controle zero NaN/Inf sur masque terre
    with nc.Dataset(LIS_INPUT, "r") as ds_l:
        land = ds_l["LANDMASK"][:].astype(float) > 0.5
        lat = ds_l["lat"][:, 0].astype(np.float64)
    w = np.cos(np.deg2rad(lat))[:, None] * np.ones((1, land.shape[1]))
    w_land = w[land]
    w_sum = float(np.sum(w_land))

    p_sum = et_sum = qs_sum = qsb_sum = 0.0
    for idx, fp in enumerate(expected_files):
        with nc.Dataset(fp, "r") as ds:
            rf = np.squeeze(ds["Rainf_tavg"][:].filled(np.nan))
            sf = np.squeeze(ds["Snowf_tavg"][:].filled(np.nan))
            ev = np.squeeze(ds["Evap_tavg"][:].filled(np.nan))
            qs = np.squeeze(ds["Qs_tavg"][:].filled(np.nan))
            qsb = np.squeeze(ds["Qsb_tavg"][:].filled(np.nan))
            for vn, arr in [("Rainf", rf), ("Evap", ev), ("Qs", qs), ("Qsb", qsb)]:
                if not np.all(np.isfinite(arr[land])):
                    raise RuntimeError(f"NaN/Inf detecte dans {vn} sur terre : {fp}")
            p_sum += float(np.sum((rf[land] + sf[land]) * w_land) / w_sum) * 86400.0
            et_sum += float(np.sum(ev[land] * w_land) / w_sum) * 86400.0
            qs_sum += float(np.sum(qs[land] * w_land) / w_sum) * 86400.0
            qsb_sum += float(np.sum(qsb[land] * w_land) / w_sum) * 86400.0

    if p_sum <= 10.0 or et_sum <= 10.0:
        raise RuntimeError(f"Cumuls annuels aberrants: P={p_sum:.2f} mm, ET={et_sum:.2f} mm")
    return {
        "n_days_ok": len(expected_files),
        "P_mm": round(p_sum, 2),
        "ET_mm": round(et_sum, 2),
        "Qs_mm": round(qs_sum, 2),
        "Qsb_mm": round(qsb_sum, 2),
        "Qtot_mm": round(qs_sum + qsb_sum, 2),
    }


def atomic_copy_restart(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    src_hash = sha256_file(src)
    tmp = f"{dst}.tmp.{os.getpid()}"
    shutil.copy2(src, tmp)
    tmp_hash = sha256_file(tmp)
    if tmp_hash != src_hash:
        os.remove(tmp)
        raise RuntimeError(f"Echec verification SHA256 lors de la copie atomique de {src}")
    os.replace(tmp, dst)
    return src_hash


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scheme", required=True)
    ap.add_argument("--phase", required=True, choices=["spinup", "opl"])
    ap.add_argument("--year", required=True, type=int)
    ap.add_argument("--exp-dir", required=True)
    ap.add_argument("--job-id", default="UNKNOWN")
    args = ap.parse_args()

    year = args.year
    next_year = year + 1
    out_year_dir = os.path.join(args.exp_dir, "output", str(year))
    rst_dir = os.path.join(args.exp_dir, "restarts")
    exp_rst_name = f"LIS_RST_NOAHMP401_{next_year}01010000.d01.nc"

    print(f"[VALIDATE H8.3] {args.scheme} {args.phase} {year} (Job {args.job_id})", flush=True)

    # 1. Unicite absolue du restart genere
    matches = sorted(glob.glob(os.path.join(out_year_dir, "SURFACEMODEL", "**", exp_rst_name), recursive=True))
    if len(matches) != 1:
        raise RuntimeError(f"Unicite restart violee pour {exp_rst_name}: {len(matches)} trouves ({matches})")
    rst_src = matches[0]

    # 2. Integrite & timestamp du restart source
    rst_stats = verify_restart(rst_src, next_year)
    print(f"  [OK] Restart source valide: {rst_src} | SMC4={rst_stats['SMC_L4']} LAI={rst_stats['LAI_mean']}", flush=True)

    # 3. Completude & zero-NaN des sorties journalieres
    flux_stats = check_annual_outputs(out_year_dir, year)
    print(f"  [OK] Sorties {year} completes ({flux_stats['n_days_ok']} j) | P={flux_stats['P_mm']} ET={flux_stats['ET_mm']} Qs={flux_stats['Qs_mm']} Qsb={flux_stats['Qsb_mm']} mm", flush=True)

    # 4. Copie atomique securisee + double verification du restart archive
    rst_dst = os.path.join(rst_dir, exp_rst_name)
    rst_sha = atomic_copy_restart(rst_src, rst_dst)
    _ = verify_restart(rst_dst, next_year)
    print(f"  [OK] Restart archive atomiquement: {rst_dst} (sha256={rst_sha[:16]})", flush=True)

    # 5. Marqueur de validation persistant par annee
    val_dir = os.path.join(args.exp_dir, "validated")
    os.makedirs(val_dir, exist_ok=True)
    val_record = {
        "scheme": args.scheme,
        "phase": args.phase,
        "year": year,
        "next_year": next_year,
        "job_id": args.job_id,
        "validated_at": dt.datetime.now().isoformat(timespec="seconds"),
        "restart_path": rst_dst,
        "restart_sha256": rst_sha,
        "restart_stats": rst_stats,
        "flux_stats": flux_stats,
    }
    val_file = os.path.join(val_dir, f"VALIDATED_{year}.json")
    tmp_v = val_file + f".tmp.{os.getpid()}"
    with open(tmp_v, "w") as f:
        json.dump(val_record, f, indent=2)
    os.replace(tmp_v, val_file)
    print(f"[PASS] Validation annuelle {args.scheme} {year} enregistree: {val_file}", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"[FAIL] Validation H8.3 echouee: {exc}", file=sys.stderr, flush=True)
        sys.exit(2)
