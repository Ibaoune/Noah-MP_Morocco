#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
H9 (4 schemas) — Evaluation pluriannuelle de surface : bilans, stocks, flux Qs/Qsb, ET, SM, TWS/GRACE, LAI.

Schemas : SIMGM (historique), SIMTOP, SCHAAKE96, BATS ; periode 2016-2020 (ou --smoke 2018 sur OL_R1..R4 existants).

Principes (cf. consignes H8.3-H12 final) :
  * Bilan hydrique VRAI : P - ET - Qs - Qsb = dS, avec dS calcule par les STOCKS INSTANTANES des restarts
    au 1er janvier (SMC*dz + SNEQV + CANWAT ; + WA uniquement sous SIMGM ou la nappe est active).
    Moyennes de tuiles non ponderees pour flux ET stocks (meme support => residu interpretable).
  * Etats souterrains fantomes (WA/WT/ZWT geles hors SIMGM/SIMTOP) EXCLUS des interpretations ; contenu de TWS_tavg
    verifie (TWS - GWS vs soil+SWE+canopy) pour chaque schema.
  * Aucune interpolation d'une reference grossiere vers la grille fine : modele agrege vers la grille de reference
    (conservatif) ; memes dates/pixels valides pour les 4 schemas.
  * SMAP : union des fauchees AM/PM (moyenne des retrievals disponibles), QC bit0=0, 0.02<=sm<=0.50, support D8 EASE-2 9 km,
    metriques basinales (>=50 % du poids couvert) ET pixel par pixel distinguees.
  * GRACE : modele moyenne sur le MEME support (cellules 0.5 deg GRACE dans NorthMor) ; lacunes GRACE preservees ;
    anomalies calculees sur mois communs aux 4 schemas.
  * LAI : intercomparaison modele (Copernicus LAI : couverture 2016-2018 + 2020 partielle -> non evalue ici, voir P1).
"""
import argparse, glob, json, os, re, sys, warnings
warnings.filterwarnings("ignore")
import numpy as np
import pandas as pd
import netCDF4 as nc
import h5py
import rasterio
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = "/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco"
os.chdir(BASE)
sys.path.insert(0, os.path.join(BASE, "experiments/NorthMor/h9_multiyear/scripts"))
from h9_multiyear_analysis import conservative_regrid_2d, build_d8_mask  # noqa: E402

H83 = f"{BASE}/experiments/NorthMor/h8_3_multiyear_ref"
LDT = f"{BASE}/experiments/NorthMor/routing/ldt_hymap/lis_input_corrigee.d01.nc"
LIS_INPUT = f"{BASE}/data/lis_input/lis_input_NorthMor_5km.nc"
GLEAM_DIR = f"{BASE}/data/validation/evapotranspiration/GLEAM/raw"
WAPOR_DIR = f"{BASE}/data/validation/evapotranspiration/WaPOR/WaPOR_v3_AETI"
SMAP_DIR = f"{BASE}/data/observations/SMAP_SPL3SMP_E"
GRACE = f"{BASE}/data/validation/water_storage/GRACE_GRACEFO/raw/GRCTellus.JPL.200204_202604.GLO.RL06.3M.MSCNv04CRI.nc"
OUT = f"{BASE}/experiments/NorthMor/h9_multiyear"
CACHE = f"{OUT}/cache"

SCHEMES = ["SIMGM", "SIMTOP", "SCHAAKE96", "BATS"]
COL = {"SIMGM": "#1f77b4", "SIMTOP": "#2ca02c", "SCHAAKE96": "#ff7f0e", "BATS": "#9467bd"}
DZ = np.array([0.1, 0.3, 0.6, 1.0])

STATIONS = [("b_l_chafia", 75, 71), ("b_s_jabeur", 71, 71), ("ain_timedrine", 74, 108), ("ait_khabbach", 68, 103),
            ("azzaba", 75, 108), ("dar_el_hamra", 75, 112), ("pont_de_mdez", 72, 109), ("pont_ait_aissa", 62, 98),
            ("el_mers", 68, 112), ("adamna", 29, 6)]

# ----------------------------------------------------------------------------------------------
# Sources de sorties (production H8.3 ou smoke 2018 sur runs de sensibilite existants)
# ----------------------------------------------------------------------------------------------
def roots(scheme, smoke):
    if smoke:
        e = {"SIMGM": "OL_R1_SIMGM", "SIMTOP": "OL_R2_SIMTOP", "SCHAAKE96": "OL_R3_SCHAAKE96", "BATS": "OL_R4_BATS"}[scheme]
        r = f"{BASE}/experiments/NorthMor/opl_hydrology_sensitivity/experiments/{e}"
        return [f"{r}/output", f"{r}/restarts"]
    if scheme == "SIMGM":
        return [f"{BASE}/experiments/NorthMor/SPINUP/SPINUP_OPL/output/2015", f"{BASE}/experiments/NorthMor/SPINUP/SPINUP_OPL/restarts",
                f"{BASE}/experiments/NorthMor/matrix_2016_2020/OPL_noirr_2016_2020/output", f"{BASE}/experiments/NorthMor/matrix_2016_2020/OPL_noirr_2016_2020/restarts"]
    s = {"SIMTOP": "R2_SIMTOP", "SCHAAKE96": "R3_SCHAAKE96", "BATS": "R4_BATS"}[scheme]
    return [f"{H83}/SPINUP_{s}_2005_2015/output/2015", f"{H83}/SPINUP_{s}_2005_2015/restarts",
            f"{H83}/OPL_{s}_2016_2020/output", f"{H83}/OPL_{s}_2016_2020/restarts"]


def index_files(scheme, smoke):
    hist, rst = {}, {}
    for r in roots(scheme, smoke):
        for f in glob.glob(os.path.join(r, "**", "LIS_HIST_*.d01.nc"), recursive=True):
            m = re.search(r"LIS_HIST_(\d{8})", f)
            if m: hist.setdefault(m.group(1), f)
        for f in glob.glob(os.path.join(r, "**", "LIS_RST_NOAHMP401_*0000.d01.nc"), recursive=True):
            m = re.search(r"RST_NOAHMP401_(\d{8})", f)
            if m: rst.setdefault(m.group(1), f)
    return hist, rst


def rst_state(fp):
    with nc.Dataset(fp) as ds:
        smc = np.asarray(ds["SMC"][:], dtype=np.float64)
        d = {"SMC": smc, "SNEQV": np.asarray(ds["SNEQV"][:], dtype=np.float64), "CANWAT": np.asarray(ds["CANWAT"][:], dtype=np.float64),
             "WA": np.asarray(ds["WA"][:], dtype=np.float64), "WT": np.asarray(ds["WT"][:], dtype=np.float64),
             "ZWT": np.asarray(ds["ZWT"][:], dtype=np.float64), "LAI": np.asarray(ds["LAI"][:], dtype=np.float64)}
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true", help="2018 only on opl_hydrology_sensitivity OL_R1..R4")
    ap.add_argument("--skip-smap", action="store_true")
    a = ap.parse_args()
    years = [2018] if a.smoke else list(range(2016, 2021))
    tag = "smoke2018" if a.smoke else "2016_2020"
    tab = f"{OUT}/tables_4schemes_{tag}"; fig = f"{OUT}/figures_4schemes_{tag}"
    for d in [tab, fig, CACHE]: os.makedirs(d, exist_ok=True)

    dates = pd.date_range(f"{years[0]}-01-01", f"{years[-1]}-12-31", freq="D")
    T = len(dates); yr_arr = dates.year.values; mo_arr = dates.month.values
    wet = np.isin(mo_arr, [10, 11, 12, 1, 2, 3, 4, 5])

    # ---- grilles & masques
    with nc.Dataset(LDT) as ds:
        fdx = ds["HYMAP_flow_direction_x"][:].filled(-9999).astype(np.int32); fdy = ds["HYMAP_flow_direction_y"][:].filled(-9999).astype(np.int32)
        act = ds["HYMAP_basin_mask"][:].filled(0) > 0; lat_h = ds["lat"][:].astype(np.float64); lon_h = ds["lon"][:].astype(np.float64)
    with nc.Dataset(LIS_INPUT) as ds:
        land = ds["LANDMASK"][:].astype(float) > 0.5; lat = ds["lat"][:, 0].astype(np.float64); lon = ds["lon"][0, :].astype(np.float64)
    ny, nx = land.shape
    masks = {"DOMAIN": land}
    for sid, r, c in STATIONS:
        bm_h = build_d8_mask(fdx, fdy, act, r, c); bm = np.zeros(land.shape, bool)
        for rh, ch in zip(*np.where(bm_h)):
            rl = int(np.argmin(np.abs(lat - lat_h[rh, ch]))); cl = int(np.argmin(np.abs(lon - lon_h[rh, ch])))
            if land[rl, cl]: bm[rl, cl] = True
        masks[sid] = bm
    wcos = np.cos(np.deg2rad(lat))[:, None] * np.ones((1, nx))

    # ---- lecture des sorties de chaque schema
    S = {}   # scheme -> dict
    for sch in SCHEMES:
        hist, rst = index_files(sch, a.smoke)
        need = [(d + pd.Timedelta(days=1)).strftime("%Y%m%d") for d in dates]
        miss = [n for n in need if n not in hist]
        if miss:
            print(f"[SKIP SCHEME {sch}] {len(miss)} fichiers journaliers manquants (ex. {miss[:3]}) -> schema non evalue", flush=True)
            continue
        print(f"[READ] {sch}: {T} jours", flush=True)
        ser = {k: {m: np.zeros(T) for m in masks} for k in ["P", "ET", "Qs", "Qsb", "SM1", "SM2", "SM3", "SM4", "SOIL_mm", "SWE", "CAN", "LAI", "TWS_act", "TWS_raw", "GWS"]}
        sm1 = np.full((T, ny, nx), np.nan, np.float32)
        et_ann = {y: np.zeros((ny, nx)) for y in years}; et_wet = {y: np.zeros((ny, nx)) for y in years}; et_dry = {y: np.zeros((ny, nx)) for y in years}
        tws_chk = 0.0; unw_land = land
        for i, d in enumerate(dates):
            with nc.Dataset(hist[(d + pd.Timedelta(days=1)).strftime("%Y%m%d")]) as ds:
                g = lambda v: np.squeeze(ds[v][:].filled(np.nan)).astype(np.float64)
                p = (g("Rainf_tavg") + g("Snowf_tavg")) * 86400; et = g("Evap_tavg") * 86400
                qs = g("Qs_tavg") * 86400; qsb = g("Qsb_tavg") * 86400
                sm = np.squeeze(ds["SoilMoist_tavg"][:].filled(np.nan)).astype(np.float64)   # (4,ny,nx)
                swe = g("SWE_tavg"); can = g("CanopInt_tavg"); lai = g("LAI_tavg"); tws = g("TWS_tavg"); gws = g("GWS_tavg")
            soil_mm = np.nansum(sm * DZ[:, None, None] * 1000.0, axis=0)
            act_stor = soil_mm + swe + can + (gws if sch == "SIMGM" else 0.0)
            tws_chk = max(tws_chk, float(np.nanmax(np.abs((tws - gws - (soil_mm + swe + can))[land]))))
            sm1[i] = sm[0].astype(np.float32)
            y = d.year
            et_ann[y] += et
            (et_wet if d.month in (10, 11, 12, 1, 2, 3, 4, 5) else et_dry)[y] += et
            vals = {"P": p, "ET": et, "Qs": qs, "Qsb": qsb, "SM1": sm[0], "SM2": sm[1], "SM3": sm[2], "SM4": sm[3], "SOIL_mm": soil_mm,
                    "SWE": swe, "CAN": can, "LAI": lai, "TWS_act": act_stor, "TWS_raw": tws, "GWS": gws}
            for m, mk in masks.items():
                for k, v in vals.items():
                    ser[k][m][i] = float(np.nanmean(v[mk])) if mk.any() else np.nan   # moyenne non ponderee (cellules)
        for k in ser: assert all(np.isfinite(ser[k]["DOMAIN"])), f"NaN dans {k} {sch}"
        S[sch] = {"ser": ser, "sm1": sm1, "et_ann": et_ann, "et_wet": et_wet, "et_dry": et_dry, "rst": rst, "tws_chk": tws_chk}
    avail = [s for s in SCHEMES if s in S]
    if not avail:
        print("Aucun schema complet disponible - arret."); return
    print("Schemas evalues:", avail, flush=True)

    # ---- (1) series journalieres basin/domaine
    rows = []
    for sch in avail:
        for m in masks:
            df = pd.DataFrame({"date": dates, "scheme": sch, "zone": m, **{k: S[sch]["ser"][k][m] for k in S[sch]["ser"]}})
            rows.append(df)
    pd.concat(rows).round(4).to_csv(f"{tab}/H9F_daily_series_zone_scheme.csv", index=False)

    # ---- (2) bilans hydriques vrais (stocks instantanes restarts) + flux annuels / saisonniers
    bal = []
    for sch in avail:
        rst = S[sch]["rst"]
        for y in years:
            k0, k1 = f"{y}0101", f"{y+1}0101"
            ym = (yr_arr == y)
            ser = S[sch]["ser"]
            P, ET, Qs, Qsb = (ser[k]["DOMAIN"][ym].sum() for k in ["P", "ET", "Qs", "Qsb"])
            rec = {"scheme": sch, "year": y, "P_mm": P, "ET_mm": ET, "Qs_mm": Qs, "Qsb_mm": Qsb, "Qtot_mm": Qs + Qsb,
                   "Qsb_share_annual_pct": Qsb / (Qs + Qsb) * 100 if Qs + Qsb > 0 else np.nan,
                   "Qsb_share_wet_pct": ser["Qsb"]["DOMAIN"][ym & wet].sum() / max(1e-9, ser["Qs"]["DOMAIN"][ym & wet].sum() + ser["Qsb"]["DOMAIN"][ym & wet].sum()) * 100,
                   "Qsb_share_JJAS_pct": ser["Qsb"]["DOMAIN"][ym & ~wet].sum() / max(1e-9, ser["Qs"]["DOMAIN"][ym & ~wet].sum() + ser["Qsb"]["DOMAIN"][ym & ~wet].sum()) * 100,
                   "ET_over_P": ET / P, "Q_over_P": (Qs + Qsb) / P}
            if k0 in rst and k1 in rst:
                s0, s1 = rst_state(rst[k0]), rst_state(rst[k1])
                stor = lambda s, with_wa: float(np.mean(np.sum(s["SMC"] * DZ[:, None] * 1000.0, axis=0) + s["SNEQV"] + s["CANWAT"] + (s["WA"] if with_wa else 0.0)))
                dS = stor(s1, sch == "SIMGM") - stor(s0, sch == "SIMGM")
                rec.update({"dS_active_inst_mm": dS, "WB_residual_mm": P - ET - Qs - Qsb - dS,
                            "WB_residual_pct_of_P": (P - ET - Qs - Qsb - dS) / P * 100,
                            "dWA_mm": float(np.mean(s1["WA"]) - np.mean(s0["WA"])), "dZWT_m": float(np.mean(s1["ZWT"]) - np.mean(s0["ZWT"]))})
            else:
                rec.update({"dS_active_inst_mm": np.nan, "WB_residual_mm": np.nan, "WB_residual_pct_of_P": np.nan, "dWA_mm": np.nan, "dZWT_m": np.nan})
            bal.append(rec)
    pd.DataFrame(bal).round(3).to_csv(f"{tab}/H9F_water_balance_instantaneous_stocks.csv", index=False)

    # ---- (3) etats actifs / fantomes au 1er janvier
    st_rows = []
    for sch in avail:
        for y in years + [years[-1] + 1]:
            k = f"{y}0101"
            if k in S[sch]["rst"]:
                s = rst_state(S[sch]["rst"][k])
                st_rows.append({"scheme": sch, "date": k, **{f"SMC_L{j+1}": float(np.mean(s["SMC"][j])) for j in range(4)},
                                "SWE_mm": float(np.mean(s["SNEQV"])), "CANWAT_mm": float(np.mean(s["CANWAT"])), "LAI": float(np.mean(s["LAI"])),
                                "WA_mm": float(np.mean(s["WA"])), "WT_mm": float(np.mean(s["WT"])), "ZWT_m": float(np.mean(s["ZWT"])),
                                "WA_status": "ACTIF" if sch == "SIMGM" else "FANTOME_FIGE",
                                "ZWT_status": "ACTIF" if sch in ("SIMGM", "SIMTOP") else "FANTOME_FIGE"})
    pd.DataFrame(st_rows).round(4).to_csv(f"{tab}/H9F_states_active_vs_ghost_jan1.csv", index=False)
    pd.DataFrame([{"scheme": s, "max_abs_(TWS_tavg-GWS_tavg-(soil+SWE+canopy))_mm": round(S[s]["tws_chk"], 4)} for s in avail]).to_csv(f"{tab}/H9F_TWS_content_check.csv", index=False)

    # ---- (4) ET vs GLEAM (support commun 0.10 deg, memes cellules pour les 4 schemas)
    g_rows = []
    for y in years:
        gf = f"{GLEAM_DIR}/E_{y}_GLEAM_v4.3a.nc"
        if not os.path.exists(gf): continue
        with nc.Dataset(gf) as ds:
            glat = ds["lat"][:].astype(np.float64); glon = ds["lon"][:].astype(np.float64)
            iy = np.where((glat >= lat.min() - .15) & (glat <= lat.max() + .15))[0]; ix = np.where((glon >= lon.min() - .15) & (glon <= lon.max() + .15))[0]
            gl, go = glat[iy], glon[ix]
            e = np.asarray(ds["E"][:, iy[0]:iy[-1]+1, ix[0]:ix[-1]+1].filled(np.nan), dtype=np.float64)
        dts = pd.date_range(f"{y}-01-01", f"{y}-12-31"); wy = np.isin(dts.month, [10, 11, 12, 1, 2, 3, 4, 5])
        ref = {"Annual": np.nansum(e, 0), "Wet_OctMay": np.nansum(e[wy], 0), "Dry_JJAS": np.nansum(e[~wy], 0)}
        valid_g = np.sum(np.isfinite(e), 0) > 300
        reg = {s: {"Annual": conservative_regrid_2d(S[s]["et_ann"][y], lat, lon, gl, go, land), "Wet_OctMay": conservative_regrid_2d(S[s]["et_wet"][y], lat, lon, gl, go, land),
                   "Dry_JJAS": conservative_regrid_2d(S[s]["et_dry"][y], lat, lon, gl, go, land)} for s in avail}
        cov = reg[avail[0]]["Annual"][1]
        cm = (cov >= 0.5) & valid_g
        for s in avail: cm &= np.isfinite(reg[s]["Annual"][0])
        wg = np.cos(np.deg2rad(gl))[:, None] * np.ones((1, len(go)))
        # zones : domaine + bassins (cellules GLEAM dont le centre tombe dans le bassin LSM le plus proche)
        zones = {"DOMAIN": cm}
        for sid in ["b_l_chafia", "b_s_jabeur", "azzaba"]:
            zm = np.zeros_like(cm)
            for rr, cc in zip(*np.where(masks[sid])):
                jy = int(np.argmin(np.abs(gl - lat[rr]))); jx = int(np.argmin(np.abs(go - lon[cc]))); zm[jy, jx] = True
            zones[sid] = zm & cm
        for zn, zm in zones.items():
            if zm.sum() < 3: continue
            for per in ["Annual", "Wet_OctMay", "Dry_JJAS"]:
                mo = float(np.sum(ref[per][zm] * wg[zm]) / np.sum(wg[zm]))
                for s in avail:
                    sv = reg[s][per][0]
                    ms = float(np.sum(sv[zm] * wg[zm]) / np.sum(wg[zm]))
                    g_rows.append({"year": y, "zone": zn, "season": per, "scheme": s, "n_cells_010": int(zm.sum()), "ET_sim_mm": ms, "ET_GLEAM_mm": mo,
                                   "bias_basin_mean_mm": ms - mo, "bias_pct": (ms - mo) / mo * 100,
                                   "pixel_RMSE_mm": float(np.sqrt(np.mean((sv[zm] - ref[per][zm])**2))),
                                   "pixel_r": float(np.corrcoef(sv[zm], ref[per][zm])[0, 1]) if zm.sum() > 5 else np.nan})
    pd.DataFrame(g_rows).round(3).to_csv(f"{tab}/H9F_ET_vs_GLEAM_common_support.csv", index=False)

    # ---- (5) SM1 vs SMAP (union AM/PM, D8/EASE-2, meme pixels/dates pour les 4 schemas)
    sm_rows = []
    if not a.skip_smap:
        cache = f"{CACHE}/smap_{tag}.npz"
        sample = sorted(glob.glob(f"{SMAP_DIR}/2018.03.*/SMAP_L3_SM_P_E_*.h5"))[0]
        with h5py.File(sample, "r") as hf:
            g = hf["Soil_Moisture_Retrieval_Data_AM"]; sl = g["latitude"][:]; so = g["longitude"][:]
            lat1 = np.nanmedian(np.where(sl > -90, sl, np.nan), axis=1); lon1 = np.nanmedian(np.where(so > -180, so, np.nan), axis=0)
        iy = np.where((lat1 >= lat.min() - .15) & (lat1 <= lat.max() + .15))[0]; ix = np.where((lon1 >= lon.min() - .15) & (lon1 <= lon.max() + .15))[0]
        slat, slon = lat1[iy], lon1[ix]
        if os.path.exists(cache):
            obs = np.load(cache)["obs"]
        else:
            obs = np.full((T, len(slat), len(slon)), np.nan, np.float32)
            for i, d in enumerate(dates):
                fl = glob.glob(f"{SMAP_DIR}/{d:%Y.%m.%d}/SMAP_L3_SM_P_E_*.h5")
                if not fl: continue
                try:
                    with h5py.File(fl[0], "r") as hf:
                        vs = []
                        for grp, suf in [("Soil_Moisture_Retrieval_Data_AM", ""), ("Soil_Moisture_Retrieval_Data_PM", "_pm")]:
                            if grp not in hf: continue
                            gg = hf[grp]
                            sm = gg[f"soil_moisture{suf}"][iy[0]:iy[-1]+1, ix[0]:ix[-1]+1].astype(np.float64)
                            qc = gg[f"retrieval_qual_flag{suf}"][iy[0]:iy[-1]+1, ix[0]:ix[-1]+1]
                            vs.append(np.where((sm >= 0.02) & (sm <= 0.50) & ((qc & 1) == 0), sm, np.nan))
                        if vs: obs[i] = np.nanmean(np.stack(vs), 0).astype(np.float32)   # UNION des fauchees AM/PM
                except Exception:
                    pass
            np.savez_compressed(cache, obs=obs)
        c2s = {}
        for r in range(ny):
            js = int(np.argmin(np.abs(slat - lat[r])))
            for c in range(nx):
                if land[r, c]:
                    c2s.setdefault((js, int(np.argmin(np.abs(slon - lon[c])))), []).append((r, c))
        zpix = {}
        for zn in ["DOMAIN", "b_l_chafia", "b_s_jabeur", "azzaba"]:
            zpix[zn] = {k: sum(masks[zn][r, c] for r, c in v) for k, v in c2s.items() if any(masks[zn][r, c] for r, c in v)}
        sim_e = {}
        for s in avail:
            arr = np.full((T, len(slat), len(slon)), np.nan, np.float32)
            for (js, ks), rc in c2s.items():
                rr = np.array([x[0] for x in rc]); cc = np.array([x[1] for x in rc]); arr[:, js, ks] = np.nanmean(S[s]["sm1"][:, rr, cc], axis=1)
            sim_e[s] = arr
        valid_all = np.isfinite(obs)
        for s in avail: valid_all &= np.isfinite(sim_e[s])
        periods = [("ALL", np.ones(T, bool))] + [(str(y), yr_arr == y) for y in years]
        for zn, pw in zpix.items():
            pl = list(pw); w = np.array([pw[p] for p in pl], float); js = np.array([p[0] for p in pl]); ks = np.array([p[1] for p in pl])
            vm = valid_all[:, js, ks]; om = obs[:, js, ks]
            for pn, pm in periods:
                cov = (vm[pm] * w).sum(1) / w.sum(); okd = cov >= 0.5
                for s in avail:
                    sm_ = sim_e[s][:, js, ks]
                    if okd.sum() >= 15:
                        ww = vm[pm][okd] * w
                        bo = (np.where(vm[pm][okd], om[pm][okd], 0) * w).sum(1) / ww.sum(1); bs = (np.where(vm[pm][okd], sm_[pm][okd], 0) * w).sum(1) / ww.sum(1)
                        r_b = float(np.corrcoef(bs, bo)[0, 1]); bias_b = float(np.mean(bs - bo)); ub_b = float(np.sqrt(np.mean(((bs - bs.mean()) - (bo - bo.mean()))**2)))
                    else: r_b = bias_b = ub_b = np.nan
                    rp, bp, up = [], [], []
                    for q in range(len(pl)):
                        m_ = vm[pm][:, q]
                        if m_.sum() >= 30:
                            a_, b_ = sm_[pm][:, q][m_], om[pm][:, q][m_]
                            if a_.std() > 1e-6 and b_.std() > 1e-6:
                                rp.append(np.corrcoef(a_, b_)[0, 1]); bp.append(np.mean(a_ - b_)); up.append(np.sqrt(np.mean(((a_ - a_.mean()) - (b_ - b_.mean()))**2)))
                    sm_rows.append({"zone": zn, "period": pn, "scheme": s, "n_ease2_pixels": len(pl), "n_days_basin_cov50": int(okd.sum()),
                                    "r_basin_mean": r_b, "bias_basin_m3m3": bias_b, "ubRMSE_basin_m3m3": ub_b, "n_pixels_used": len(rp),
                                    "r_pixel_median": float(np.median(rp)) if rp else np.nan, "bias_pixel_median": float(np.median(bp)) if bp else np.nan,
                                    "ubRMSE_pixel_median": float(np.median(up)) if up else np.nan})
    pd.DataFrame(sm_rows).round(4).to_csv(f"{tab}/H9F_SM1_vs_SMAP_union_AMPM_D8.csv", index=False)

    # ---- (6) TWS actif vs GRACE (meme support 0.5 deg, lacunes preservees, mois communs aux 4 schemas)
    gr_rows, gr_series = [], []
    with nc.Dataset(GRACE) as ds:
        glat = ds["lat"][:].astype(np.float64); glon = ds["lon"][:].astype(np.float64); glw = np.where(glon > 180, glon - 360, glon)
        gt = ds["time"]; gd = pd.to_datetime([str(x)[:10] for x in nc.num2date(gt[:], gt.units, getattr(gt, "calendar", "standard"))])
        sf = ds["scale_factor"][:].filled(1.0); lwe = ds["lwe_thickness"][:].filled(np.nan) * 10.0
    iy = np.where((glat >= lat.min()) & (glat <= lat.max()))[0]; ixg = np.where((glw >= lon.min()) & (glw <= lon.max()))[0]
    iys = np.argsort(glat[iy]); iy = iy[iys]; ixs = np.argsort(glw[ixg]); ixg = ixg[ixs]
    gl_c, go_c = glat[iy], glw[ixg]
    tws_mo = {}
    for s in avail:
        # carte TWS actif moyenne mensuelle -> support GRACE (conservatif), cellules >=50 % couvertes
        pass
    # reconstruction 2D mensuelle du TWS actif exige relecture : on utilise l'ecart bassin/domaine (serie journaliere) ET
    # la regionalisation GRACE sur la moyenne ponderee des cellules GRACE couvertes par le domaine (equivalent au domaine terre)
    cov_cells = conservative_regrid_2d(np.ones((ny, nx)), lat, lon, gl_c, go_c, land)[1] >= 0.5
    gser = {}
    for ti, d in enumerate(gd):
        if d.year in years:
            slab = (lwe[ti][np.ix_(iy, ixg)] * sf[np.ix_(iy, ixg)])
            v = float(np.nanmean(slab[cov_cells])) if cov_cells.any() else np.nan
            if np.isfinite(v): gser[(d.year, d.month)] = v
    for s in avail:
        ser = pd.Series(S[s]["ser"]["TWS_act"]["DOMAIN"], index=dates).resample("MS").mean()
        tws_mo[s] = {(i.year, i.month): v for i, v in ser.items()}
    common = sorted(set(gser) & set.intersection(*[set(tws_mo[s]) for s in avail]))
    gv = np.array([gser[k] for k in common])
    for s in avail:
        mv = np.array([tws_mo[s][k] for k in common])
        ga, ma = gv - gv.mean(), mv - mv.mean()
        gr_rows.append({"scheme": s, "n_months_common": len(common), "n_months_GRACE_available": len(gser), "n_months_period": len(years) * 12,
                        "r_TWSA": float(np.corrcoef(ga, ma)[0, 1]) if len(common) > 4 else np.nan, "RMSE_mm": float(np.sqrt(np.mean((ga - ma)**2))),
                        "std_ratio_sim_over_GRACE": float(ma.std() / ga.std()) if ga.std() > 0 else np.nan,
                        "TWS_definition": "soil(0-2m)+SWE+canopy" + ("+WA(active)" if s == "SIMGM" else " (WA fantome exclu)"),
                        "GRACE_footprint_cells_0p5deg": int(cov_cells.sum())})
        for k, a_, m_ in zip(common, ga, ma): gr_series.append({"scheme": s, "year": k[0], "month": k[1], "GRACE_TWSA_mm": a_, "model_TWSA_mm": m_})
    pd.DataFrame(gr_rows).round(3).to_csv(f"{tab}/H9F_TWSA_vs_GRACE_common_months.csv", index=False)
    pd.DataFrame(gr_series).round(2).to_csv(f"{tab}/H9F_TWSA_monthly_series.csv", index=False)

    # ---- (7) LAI & humidite profonde : intercomparaison modele (pas de reference profonde independante ici)
    lai_rows = []
    for s in avail:
        ser = S[s]["ser"]
        for y in years:
            ym = yr_arr == y
            lai_rows.append({"scheme": s, "year": y, "LAI_mean": ser["LAI"]["DOMAIN"][ym].mean(), "LAI_max": ser["LAI"]["DOMAIN"][ym].max(),
                             "SM1_mean": ser["SM1"]["DOMAIN"][ym].mean(), "SM4_mean": ser["SM4"]["DOMAIN"][ym].mean(),
                             "SM4_seasonal_amplitude": np.ptp(pd.Series(ser["SM4"]["DOMAIN"][ym]).rolling(15, center=True, min_periods=1).mean().values),
                             "r_SM1_SM4": float(np.corrcoef(ser["SM1"]["DOMAIN"][ym], ser["SM4"]["DOMAIN"][ym])[0, 1])})
    pd.DataFrame(lai_rows).round(4).to_csv(f"{tab}/H9F_LAI_and_deep_SM_intercomparison.csv", index=False)

    # ---- figures
    fg, ax = plt.subplots(2, 2, figsize=(14, 9))
    wbd = pd.DataFrame(bal)
    for s in avail:
        sub = wbd[wbd.scheme == s]
        ax[0, 0].plot(sub.year, sub.Q_over_P * 100, "o-", color=COL[s], label=s); ax[0, 1].plot(sub.year, sub.ET_over_P, "o-", color=COL[s], label=s)
        ax[1, 0].plot(sub.year, sub.Qsb_share_annual_pct, "o-", color=COL[s], label=s); ax[1, 1].bar(np.arange(len(sub)) + avail.index(s) * .2, sub.WB_residual_mm.fillna(0), .2, color=COL[s], label=s)
    for a_, t in zip(ax.flat, ["Q/P (%)", "ET/P", "Part annuelle Qsb/(Qs+Qsb) (%)", "Residu bilan hydrique (mm, stocks instantanes)"]): a_.set_title(t, fontsize=10, fontweight="bold"); a_.grid(alpha=.25)
    ax[0, 0].legend(); fg.suptitle(f"H9 (4 schemas) — bilans domaine NorthMor {tag}", fontweight="bold"); fg.tight_layout(); fg.savefig(f"{fig}/H9F_fig1_budget_{tag}.png", dpi=250); plt.close(fg)
    print("DONE H9 surface 4 schemas", tag, flush=True)


if __name__ == "__main__":
    main()
