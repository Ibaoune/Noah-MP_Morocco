#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
H10 — Selection multicritere Pareto des 4 schemas hydrologiques Noah-MP
(SIMGM, SIMTOP, Schaake96, BATS) sur les 3 routeurs complets 4 schemas :
  - H2_L0       (HyMAP-2 linres=0, reference comparative)
  - H3_KINE_FP1 (HyMAP-3 kinematic FP1 standard, LDT original)
  - H3_KINE_HGT (HyMAP-3 kinematic FP1 + HYMAP_river_height allometrique, H8.2)

Principes stricts :
  - AUCUN score global arbitrairement pondere.
  - Dominance de Pareto stricte par routeur et sur criteres communs valides.
  - Distinction explicite : valeur numerique / NA / non-reproduit.
  - Conservation de SIMGM comme reference historique d'assimilation SMAP.
"""

import os
import warnings
warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE_DIR = "/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco"
H82_TAB = os.path.join(BASE_DIR, "experiments/NorthMor/h8_2_hydraulics/tables")
REV_TAB = os.path.join(BASE_DIR, "experiments/NorthMor/h4_h7_evaluation/revision/tables")
H5_TAB = os.path.join(BASE_DIR, "experiments/NorthMor/h4_h7_evaluation/tables")

H10_ROOT = os.path.join(BASE_DIR, "experiments/NorthMor/h10_multicriteria")
TAB_DIR = os.path.join(H10_ROOT, "tables")
FIG_DIR = os.path.join(H10_ROOT, "figures")
for d in [TAB_DIR, FIG_DIR]:
    os.makedirs(d, exist_ok=True)

SCHEMES = ["SIMGM", "SIMTOP", "Schaake96", "BATS"]
COLORS = {"SIMGM": "#1f77b4", "SIMTOP": "#2ca02c", "Schaake96": "#ff7f0e", "BATS": "#9467bd"}
ROUTERS = ["H2_L0", "H3_KINE_FP1", "H3_KINE_HGT"]
SEBOU_CORE = ["ain_timedrine", "azzaba", "pont_de_mdez", "dar_el_hamra"]

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans"],
    "axes.edgecolor": "#333333",
    "axes.linewidth": 0.8,
})


def main():
    df_gen = pd.read_csv(os.path.join(H82_TAB, "H8_2_D3_general_and_flood_metrics_8stations_2018.csv"))
    df_low = pd.read_csv(os.path.join(H82_TAB, "H8_2_D5_lowflow_metrics_8stations_2018.csv"))
    df_rec = pd.read_csv(os.path.join(H82_TAB, "H8_2_D6_recessions_paired_and_common_2018.csv"))
    df_rev = pd.read_csv(os.path.join(REV_TAB, "H7_6_multicriteria_matrix_2018.csv"))
    df_qsq = pd.read_csv(os.path.join(H5_TAB, "H6_2_qs_qsb_summary_8stations_2018.csv"))
    df_grc = pd.read_csv(os.path.join(H5_TAB, "H5_4_grace_regional_twsa_2018.csv"))

    # Keep only routers with all 4 schemes completed
    avail_routers = [r for r in ROUTERS if set(df_gen[df_gen["config"] == r]["scheme"]) == set(SCHEMES)]
    print("Routers with all 4 schemes:", avail_routers, flush=True)

    # Build unified 8-dimension matrix per (router, scheme)
    rows = []
    for rtr in avail_routers:
        for sch in SCHEMES:
            g_lc = df_gen[(df_gen["config"] == rtr) & (df_gen["scheme"] == sch) & (df_gen["station_id"] == "b_l_chafia")].iloc[0]
            g_sj = df_gen[(df_gen["config"] == rtr) & (df_gen["scheme"] == sch) & (df_gen["station_id"] == "b_s_jabeur")].iloc[0]
            g_sb = df_gen[(df_gen["config"] == rtr) & (df_gen["scheme"] == sch) & (df_gen["station_id"].isin(SEBOU_CORE))]

            l_lc = df_low[(df_low["config"] == rtr) & (df_low["scheme"] == sch) & (df_low["station_id"] == "b_l_chafia")].iloc[0]
            l_sj = df_low[(df_low["config"] == rtr) & (df_low["scheme"] == sch) & (df_low["station_id"] == "b_s_jabeur")].iloc[0]

            rc_lc = df_rec[(df_rec["config"] == rtr) & (df_rec["scheme"] == sch) & (df_rec["station_id"] == "b_l_chafia")].iloc[0]
            rc_sj = df_rec[(df_rec["config"] == rtr) & (df_rec["scheme"] == sch) & (df_rec["station_id"] == "b_s_jabeur")].iloc[0]

            # Multivariable (router-invariant, from H5 revised)
            rv_lc = df_rev[(df_rev["station_id"] == "b_l_chafia") & (df_rev["scheme"] == sch)].iloc[0]
            rv_sj = df_rev[(df_rev["station_id"] == "b_s_jabeur") & (df_rev["scheme"] == sch)].iloc[0]
            rv_sb = df_rev[(df_rev["station_id"].isin(SEBOU_CORE)) & (df_rev["scheme"] == sch)]

            # Runoff partitioning Qsb/(Qs+Qsb) on Bouregreg LC
            qsb_col = [c for c in df_qsq.columns if "qsb" in c.lower() and ("share" in c.lower() or "frac" in c.lower() or "pct" in c.lower())]
            qsb_lc = np.nan
            if qsb_col:
                sub_q = df_qsq[(df_qsq["station_id"] == "b_l_chafia") & (df_qsq["scheme"] == sch)]
                if len(sub_q) > 0:
                    qsb_lc = float(sub_q[qsb_col[0]].iloc[0])

            # Explicit recession reproducibility flag (>=50% observed segments valid)
            rec_rate_lc = rc_lc["n_valid"] / rc_lc["n_obs_segs"] * 100.0 if rc_lc["n_obs_segs"] > 0 else 0.0
            rec_rate_sj = rc_sj["n_valid"] / rc_sj["n_obs_segs"] * 100.0 if rc_sj["n_obs_segs"] > 0 else 0.0
            rec_status_lc = "reproduit" if rec_rate_lc >= 50.0 else "non_reproduit"
            rec_status_sj = "reproduit" if rec_rate_sj >= 50.0 else "non_reproduit"

            # Peak error metric = |1 - med_Peak_ratio|
            pk_err_brg = 0.5 * (abs(1.0 - g_lc["med_Peak_ratio"]) + abs(1.0 - g_sj["med_Peak_ratio"]))
            lag_brg = 0.5 * (abs(g_lc["med_Lag_days"]) + abs(g_sj["med_Lag_days"]))
            kge_wet_brg = 0.5 * (g_lc["KGE_wet"] + g_sj["KGE_wet"])
            kge_ann_brg = 0.5 * (g_lc["KGE_ann"] + g_sj["KGE_ann"])
            kge_ann_seb = float(g_sb["KGE_ann"].mean())
            abs_pb_brg = 0.5 * (abs(g_lc["PBIAS_ann_pct"]) + abs(g_sj["PBIAS_ann_pct"]))
            abs_pb_seb = float(g_sb["PBIAS_ann_pct"].abs().mean())
            jjas_err_brg = 0.5 * (abs(l_lc["Qsim_mean"] - l_lc["Qobs_mean"]) + abs(l_sj["Qsim_mean"] - l_sj["Qobs_mean"]))
            dq95_brg = 0.5 * (abs(l_lc["Q95exc_ann_sim"] - l_lc["Q95exc_ann_obs"]) + abs(l_sj["Q95exc_ann_sim"] - l_sj["Q95exc_ann_obs"]))
            tau_logerr_lc = abs(np.log10(rc_lc["tau_ratio_med_valid"])) if (np.isfinite(rc_lc["tau_ratio_med_valid"]) and rc_lc["tau_ratio_med_valid"] > 0 and rec_rate_lc >= 50.0) else np.nan
            et_abs_bias = 0.5 * (abs(rv_lc["ET_bias_ann_gleam_pct"]) + abs(rv_sj["ET_bias_ann_gleam_pct"]))
            smap_r_mean = float(np.mean([rv_lc["SMAP_ts_r"], rv_sj["SMAP_ts_r"], rv_sb["SMAP_ts_r"].mean()]))

            rows.append({
                "router": rtr, "scheme": sch,
                # Dim 1: Crues & dynamique Bouregreg
                "C1_KGE_ann_Bouregreg": round(kge_ann_brg, 3),
                "C1_KGE_wet_Bouregreg": round(kge_wet_brg, 3),
                "C1_Peak_err_Bouregreg": round(pk_err_brg, 3),
                "C1_Lag_abs_d_Bouregreg": round(lag_brg, 2),
                # Dim 2: Etiages Bouregreg (JJAS & Q95)
                "C2_JJAS_abs_Qerr_m3s": round(jjas_err_brg, 3),
                "C2_dQ95exc_abs_m3s": round(dq95_brg, 3),
                # Dim 3: Recessions (LC & SJ)
                "C3_Rec_valid_rate_LC_pct": round(rec_rate_lc, 1),
                "C3_Rec_status_LC": rec_status_lc,
                "C3_Rec_status_SJ": rec_status_sj,
                "C3_Tau_log10_err_LC": round(tau_logerr_lc, 3) if np.isfinite(tau_logerr_lc) else np.nan,
                # Dim 4: Bilans volumiques (Bouregreg & Sebou)
                "C4_AbsPBIAS_Bouregreg_pct": round(abs_pb_brg, 1),
                "C4_KGE_ann_SebouCore": round(kge_ann_seb, 3),
                "C4_AbsPBIAS_SebouCore_pct": round(abs_pb_seb, 1),
                # Dim 5: ET (GLEAM 2018)
                "C5_AbsET_bias_Bouregreg_pct": round(et_abs_bias, 1),
                # Dim 6: SMAP surface SM (D8 9 km)
                "C6_SMAP_r_mean": round(smap_r_mean, 3),
                # Dim 7: Partitionnement drainage
                "C7_Qsb_share_LC_pct": round(qsb_lc, 1) if np.isfinite(qsb_lc) else np.nan,
            })

    df_mat = pd.DataFrame(rows)
    df_mat.to_csv(os.path.join(TAB_DIR, "H10_1_multicriteria_matrix_multi_router.csv"), index=False)

    # Strict Pareto dominance analysis per router (6 independent core hydrological criteria!)
    # (col, higher_is_better)
    pareto_criteria = [
        ("C1_KGE_wet_Bouregreg", True),
        ("C1_Peak_err_Bouregreg", False),
        ("C2_JJAS_abs_Qerr_m3s", False),
        ("C3_Tau_log10_err_LC", False),
        ("C4_KGE_ann_SebouCore", True),
        ("C5_AbsET_bias_Bouregreg_pct", False),
    ]

    dom_rows = []
    for rtr in avail_routers:
        sub = df_mat[df_mat["router"] == rtr].set_index("scheme")
        for s_a in SCHEMES:
            dominated_by = []
            dominates = []
            for s_b in SCHEMES:
                if s_a == s_b:
                    continue
                # Compare strictly on criteria defined for BOTH
                ge_all = True
                gt_any = False
                le_all = True
                lt_any = False
                for col, hib in pareto_criteria:
                    va, vb = sub.loc[s_a, col], sub.loc[s_b, col]
                    if not (np.isfinite(va) and np.isfinite(vb)):
                        # Treat undefined/non_reproduit as worse than valid
                        if np.isfinite(va) and not np.isfinite(vb):
                            gt_any = True
                            le_all = False
                        elif not np.isfinite(va) and np.isfinite(vb):
                            ge_all = False
                            lt_any = True
                        continue
                    diff = (va - vb) if hib else (vb - va)
                    if diff < -1e-9:
                        ge_all = False
                    if diff > 1e-9:
                        gt_any = True
                    if diff > 1e-9:
                        le_all = False
                    if diff < -1e-9:
                        lt_any = True
                if ge_all and gt_any:
                    dominates.append(s_b)
                if le_all and lt_any:
                    dominated_by.append(s_b)
            # Count how many of 6 criteria s_a wins (best among 4 schemes)
            wins = []
            for col, hib in pareto_criteria:
                vals = sub[col].dropna()
                if len(vals) == 0:
                    continue
                best_s = vals.idxmax() if hib else vals.idxmin()
                if best_s == s_a:
                    wins.append(col)
            dom_rows.append({
                "router": rtr, "scheme": s_a,
                "pareto_optimal": len(dominated_by) == 0,
                "n_dominated_by": len(dominated_by),
                "dominated_by": ";".join(dominated_by) if dominated_by else "NONE",
                "dominates": ";".join(dominates) if dominates else "NONE",
                "n_criteria_best": len(wins),
                "best_on_criteria": ";".join(wins) if wins else "NONE",
            })

    df_dom = pd.DataFrame(dom_rows)
    df_dom.to_csv(os.path.join(TAB_DIR, "H10_2_pareto_dominance_by_router.csv"), index=False)

    # Figure H10_fig1: 2x2 Pareto trade-off planes across routers (H2_L0 vs H3_KINE_FP1 vs H3_KINE_HGT)
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.5))
    markers = {"H2_L0": "o", "H3_KINE_FP1": "s", "H3_KINE_HGT": "^"}
    planes = [
        ("C1_KGE_wet_Bouregreg", "C2_JJAS_abs_Qerr_m3s", "KGE humide Bouregreg (↑ mieux)", "|Erreur Q étiage JJAS| m³/s (↓ mieux)", "Compromis Crues vs Étiages (Bouregreg)"),
        ("C1_Peak_err_Bouregreg", "C4_KGE_ann_SebouCore", "|1 − Ratio Pic| Bouregreg (↓ mieux)", "KGE annuel Haut-Sebou (↑ mieux)", "Compromis Pics Bouregreg vs Bilan Haut-Sebou"),
        ("C5_AbsET_bias_Bouregreg_pct", "C1_KGE_ann_Bouregreg", "|Biais ET GLEAM| % (↓ mieux)", "KGE annuel Bouregreg (↑ mieux)", "Compromis Cohérence ET vs Débits Bouregreg"),
        ("C3_Tau_log10_err_LC", "C2_dQ95exc_abs_m3s", "|log10(τ_sim/τ_obs)| Lalla Chafia (↓ mieux)", "|ΔQ95 annuel| m³/s (↓ mieux)", "Compromis Récessions vs Basses Eaux"),
    ]
    for ax, (xc, yc, xl, yl, title) in zip(axes.flat, planes):
        for rtr in avail_routers:
            sub = df_mat[df_mat["router"] == rtr]
            for _, row in sub.iterrows():
                xv, yv = row[xc], row[yc]
                if np.isfinite(xv) and np.isfinite(yv):
                    ax.scatter(xv, yv, s=95, color=COLORS[row["scheme"]], marker=markers.get(rtr, "o"),
                               edgecolors="#222222", lw=0.8, zorder=5)
                    if rtr == avail_routers[0]:
                        ax.annotate(row["scheme"], (xv, yv), xytext=(5, 4), textcoords="offset points",
                                    fontsize=8.5, fontweight="bold", color=COLORS[row["scheme"]])
        ax.set_xlabel(xl, fontsize=9)
        ax.set_ylabel(yl, fontsize=9)
        ax.set_title(title, fontsize=10, fontweight="bold")
        ax.grid(alpha=0.25)

    # Shared legend
    from matplotlib.lines import Line2D
    handles = [Line2D([0], [0], marker="o", color="w", markerfacecolor=COLORS[s], markeredgecolor="#222", ms=8, label=s) for s in SCHEMES]
    handles += [Line2D([0], [0], marker=markers[r], color="w", markerfacecolor="#777", markeredgecolor="#222", ms=8, label=f"Routeur: {r}") for r in avail_routers]
    fig.legend(handles=handles, loc="lower center", ncol=7, fontsize=8.5, frameon=True, bbox_to_anchor=(0.5, 0.01))
    fig.suptitle("H10 — Fronts de Pareto multicritères des 4 schémas Noah-MP selon le routeur HyMAP (2018)", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=[0, 0.06, 1, 0.96])
    for ext in ["png", "pdf"]:
        fig.savefig(os.path.join(FIG_DIR, f"H10_fig1_pareto_tradeoffs_multi_router.{ext}"), dpi=300 if ext == "png" else None, bbox_inches="tight")
    plt.close(fig)

    print("\n=== H10 MULTICRITERIA MATRIX ===", flush=True)
    print(df_mat.to_string(index=False), flush=True)
    print("\n=== H10 PARETO DOMINANCE BY ROUTER ===", flush=True)
    print(df_dom.to_string(index=False), flush=True)
    print("\nDONE H10 MULTICRITERIA PARETO!", flush=True)


if __name__ == "__main__":
    main()
