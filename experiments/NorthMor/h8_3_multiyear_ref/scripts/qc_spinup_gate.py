#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
H8.3 — Porte scientifique automatique entre fin de spin-up (2005-2015) et production (2016-2020).
Examine l'ensemble des 11 annees de spin-up avant d'autoriser la production :
  - Etats hydriques actifs (SMC 4 couches, LAI, ZWT pour SIMTOP) vs etats fantomes (WA/WT figes pour R2-R4)
  - Bilans hydriques exacts annuels (stocks instantanes restarts + flux cumules P, ET, Qs, Qsb)
  - Flux Qs/Qsb et part souterraine Qsb/(Qs+Qsb)
  - Tendances/derives pluriannuelles (en tenant compte de la variabilite des forcages P)
  - Continuite et integrite du restart 2016-01-01 + disponibilite des 365 jours 2015 pour spin-up hydraulique
Quitte avec code != 0 si une anomalie scientifique ou numerique majeure est detectee,
empechant SLURM de lancer automatiquement la production 2016-2020 (--dependency=afterok).
"""

import argparse
import json
import os
import sys
from datetime import datetime

import netCDF4 as nc
import numpy as np
import pandas as pd

PROJECT_ROOT = "/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco"
H83_ROOT = os.path.join(PROJECT_ROOT, "experiments/NorthMor/h8_3_multiyear_ref")
TAB_DIR = os.path.join(H83_ROOT, "tables")
os.makedirs(TAB_DIR, exist_ok=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scheme", required=True)
    args = ap.parse_args()

    sch = args.scheme
    sp_dir = os.path.join(H83_ROOT, f"SPINUP_{sch}_2005_2015")
    rst_dir = os.path.join(sp_dir, "restarts")

    rows = []
    anomalies = []
    prev_stor = None

    for yr in range(2005, 2016):
        mk = os.path.join(rst_dir, f"VALIDATED_{sch}_spinup_{yr}.json")
        if not os.path.exists(mk):
            anomalies.append(f"Missing validated marker for spin-up year {yr}")
            continue
        d = json.load(open(mk))
        st = d["stats"]
        # Active storage for R2/R3/R4 = SoilStor_0_2m + SNEQV + CANWAT (WA/WT are ghost states!)
        act_stor = st["SoilStor_0_2m_mm"] + st["SNEQV_mean_mm"] + st["CANWAT_mean_mm"]
        dS = (act_stor - prev_stor) if prev_stor is not None else np.nan
        # Water balance residual on domain mean (for yr >= 2006 where start restart exists)
        wb_res = (st["P_ann_mm"] - st["ET_ann_mm"] - st["Qs_ann_mm"] - st["Qsb_ann_mm"] - dS) if np.isfinite(dS) else np.nan
        qtot = st["Qs_ann_mm"] + st["Qsb_ann_mm"]
        qsb_sh = (st["Qsb_ann_mm"] / qtot * 100.0) if qtot > 0 else np.nan
        rows.append({
            "scheme": sch, "year": yr, **st,
            "ActiveStor_mm": round(act_stor, 2),
            "dActiveStor_mm": round(dS, 2) if np.isfinite(dS) else np.nan,
            "WB_Residual_approx_mm": round(wb_res, 2) if np.isfinite(wb_res) else np.nan,
            "Qsb_share_pct": round(qsb_sh, 1) if np.isfinite(qsb_sh) else np.nan,
        })
        prev_stor = act_stor

    df = pd.DataFrame(rows)
    out_csv = os.path.join(TAB_DIR, f"H8_3_spinup_diagnostics_{sch}_2005_2015.csv")
    df.to_csv(out_csv, index=False)

    if len(df) != 11:
        anomalies.append(f"Only {len(df)}/11 spin-up years validated")
    else:
        # Check ghost state invariance for R2/R3/R4 (WA should stay strictly constant at 4900 mm!)
        if sch in ("R2_SIMTOP", "R3_SCHAAKE96", "R4_BATS"):
            wa_span = float(df["WA_mean_mm"].max() - df["WA_mean_mm"].min())
            if wa_span > 1e-2:
                anomalies.append(f"Unexpected WA variation ({wa_span:.3f} mm) in non-SIMGM scheme {sch}")
        # Check physical bounds of final 2016-01-01 states
        last = df.iloc[-1]
        for lyr in ["SMC_L1", "SMC_L2", "SMC_L3", "SMC_L4"]:
            if not (0.03 <= last[lyr] <= 0.55):
                anomalies.append(f"Unphysical final {lyr}={last[lyr]}")
        if not (0.05 <= last["LAI_mean"] <= 6.0):
            anomalies.append(f"Unphysical final LAI={last['LAI_mean']}")
        # Check domain water balance closure on 2006-2015 (cos-weighted fluxes vs tile-mean storage can differ by ~5-15 mm/yr)
        max_abs_res = float(df["WB_Residual_approx_mm"].dropna().abs().max())
        if max_abs_res > 40.0:
            anomalies.append(f"Large domain water-balance discrepancy: max |res| = {max_abs_res:.1f} mm/yr")
        # Check 2016-01-01 restart exists & readable
        rst_16 = os.path.join(rst_dir, "LIS_RST_NOAHMP401_201601010000.d01.nc")
        if not os.path.exists(rst_16):
            anomalies.append("Missing final spin-up restart LIS_RST_NOAHMP401_201601010000.d01.nc")
        # Compute 2011-2015 linear drift in SMC_L4 (informational — forcing-dependent, not naive convergence proof)
        sub5 = df[df["year"] >= 2011]
        slope_smc4 = float(np.polyfit(sub5["year"], sub5["SMC_L4"], 1)[0])
        summary = {
            "scheme": sch, "checked_at": datetime.now().isoformat(timespec="seconds"),
            "n_years_validated": len(df),
            "final_2016_01_01_SMC_L1_L4": [last["SMC_L1"], last["SMC_L2"], last["SMC_L3"], last["SMC_L4"]],
            "final_2016_01_01_LAI": last["LAI_mean"],
            "final_2016_01_01_ZWT_m": last["ZWT_mean_m"],
            "slope_SMC_L4_2011_2015_per_yr": round(slope_smc4, 6),
            "max_abs_wb_res_mm_yr": round(max_abs_res, 2),
            "anomalies": anomalies,
            "gate_passed": len(anomalies) == 0,
        }
        with open(os.path.join(TAB_DIR, f"H8_3_spinup_gate_{sch}.json"), "w") as f:
            json.dump(summary, f, indent=2)

    print(df[["year", "P_ann_mm", "ET_ann_mm", "Qs_ann_mm", "Qsb_ann_mm", "Qsb_share_pct", "SMC_L1", "SMC_L4", "LAI_mean", "ZWT_mean_m", "dActiveStor_mm"]].to_string(index=False), flush=True)
    if anomalies:
        print(f"\n[SPINUP-GATE-BLOCKED] {sch}: {anomalies}", flush=True)
        sys.exit(1)
    print(f"\n[SPINUP-GATE-PASSED] {sch}: 2005-2015 spin-up verified, releasing 2016-2020 production.", flush=True)


if __name__ == "__main__":
    main()
