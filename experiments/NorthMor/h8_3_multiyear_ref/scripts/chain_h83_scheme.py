#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
H8.3 — Orchestrateur securise (SLURM --dependency=afterok) pour les spin-ups
propres (2005-2015), la porte scientifique de fin de spin-up et la production
Open-Loop (2016-2020) des schemas R2_SIMTOP, R3_SCHAAKE96 et R4_BATS.

Securisations implementees (Section 1) :
  1. Pre-flight complet des entrees 2005-2020 (MERRA-2, IMERG V07B, LDT, tables, LIS).
  2. Chainage robuste via --dependency=afterok depuis le noeud de soumission
     (aucune dependance a sbatch depuis un noeud de calcul, annulation automatique
     en cascade si un controle annuel ou la porte spin-up echoue).
  3. Validation stricte apres chaque segment annuel (validate_h83_year.py) :
     completude 365/366 j, zero NaN/Inf, unicite restart, integrite NetCDF,
     timestamp interne exact, copie atomique SHA256.
  4. Porte scientifique fin de spin-up (validate_h83_spinup.py) bloquant toute
     production 2016-2020 en cas d'anomalie majeure.
  5. Protection anti-doublons (inspection squeue) et anti-ecrasement (reprise
     automatique depuis la derniere annee validee VALIDATED_YYYY.json).
  6. Registre persistant JSON + CSV (Job IDs, statuts, dates, chemins).

Exemples :
  # Generer & verifier sans soumettre :
  python3 experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py --scheme R2_SIMTOP --full-chain

  # Soumettre (ou reprendre automatiquement depuis la derniere annee validee) :
  python3 experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py --scheme R2_SIMTOP --full-chain --submit
"""

import argparse
import csv
import datetime as dt
import glob
import json
import os
import re
import subprocess
import sys

PROJECT_ROOT = "/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco"
H83_ROOT = os.path.join(PROJECT_ROOT, "experiments/NorthMor/h8_3_multiyear_ref")
TEMPLATE = os.path.join(H83_ROOT, "templates/lis_h83_noahmp.config.template")
VAL_YEAR_PY = os.path.join(H83_ROOT, "scripts/validate_h83_year.py")
VAL_SPIN_PY = os.path.join(H83_ROOT, "scripts/validate_h83_spinup.py")
PYTHON_BIN = "/home/mohammad.elaabaribao/.conda/envs/postproc_env/bin/python"
REGISTRY_JSON = os.path.join(H83_ROOT, "h83_job_registry.json")
REGISTRY_CSV = os.path.join(H83_ROOT, "h83_job_registry.csv")

SCHEME_OPT = {
    "R2_SIMTOP": 2,
    "R3_SCHAAKE96": 3,
    "R4_BATS": 4,
}


def preflight_check():
    """Verifie la disponibilite des binaires, tables, grilles et forcages 2005-2020."""
    required_files = [
        "src/lisf/lis/LIS",
        "arch/arch_toubkal.env",
        "shared/forcing_variables.txt",
        "shared/MODEL_OUTPUT_LIST.TBL",
        "data/lis_input/lis_input_NorthMor_5km.nc",
        "data/land_params/noahmp401_parms/SOILPARM.TBL",
        "data/land_params/noahmp401_parms/GENPARM.TBL",
        "data/land_params/noahmp401_parms/MPTABLE.TBL",
    ]
    for rel in required_files:
        p = os.path.join(PROJECT_ROOT, rel)
        if not os.path.exists(p):
            raise RuntimeError(f"Pre-flight FAIL: fichier requis absent: {p}")

    for yr in range(2005, 2021):
        m3 = glob.glob(os.path.join(PROJECT_ROOT, f"data/forcing/MERRA2/MERRA2_300/Y{yr}/M*/*.nc*"))
        m4 = glob.glob(os.path.join(PROJECT_ROOT, f"data/forcing/MERRA2/MERRA2_400/Y{yr}/M*/*.nc*"))
        im = glob.glob(os.path.join(PROJECT_ROOT, f"data/forcing/IMERG/raw/{yr}*/*.HDF5"))
        if len(m3) < 1095 or len(m4) < 1095 or len(im) < 15000:
            raise RuntimeError(
                f"Pre-flight FAIL ({yr}): MERRA2_300={len(m3)}, MERRA2_400={len(m4)}, IMERG={len(im)}"
            )
    if not os.path.exists(PYTHON_BIN):
        raise RuntimeError(f"Pre-flight FAIL: Python env absent: {PYTHON_BIN}")
    print("[PREFLIGHT OK] Binaire LIS, LDT, tables, Python et forcages MERRA-2/IMERG 2005-2020 verifies.", flush=True)


def get_active_slurm_jobs():
    """Retourne un dict {job_name: job_id} des jobs actifs/en attente de l'utilisateur."""
    try:
        out = subprocess.check_output(
            ["squeue", "-u", os.environ.get("USER", "mohammad.elaabaribao"), "-h", "-o", "%i|%j|%T"],
            text=True,
        )
    except Exception:
        return {}
    active = {}
    for line in out.strip().splitlines():
        if not line.strip():
            continue
        jid, jname, st = line.split("|", 2)
        if st in ("PENDING", "RUNNING", "CONFIGURING", "COMPLETING"):
            active[jname.strip()] = (jid.strip(), st.strip())
    return active


def load_registry():
    if os.path.exists(REGISTRY_JSON):
        with open(REGISTRY_JSON, "r") as f:
            return json.load(f)
    return {"updated_at": None, "entries": []}


def save_registry(reg):
    reg["updated_at"] = dt.datetime.now().isoformat(timespec="seconds")
    tmp = REGISTRY_JSON + f".tmp.{os.getpid()}"
    with open(tmp, "w") as f:
        json.dump(reg, f, indent=2)
    os.replace(tmp, REGISTRY_JSON)

    fields = ["scheme", "phase", "step", "job_name", "job_id", "dependency", "status", "submitted_at", "config_path", "job_script", "output_dir"]
    tmp_c = REGISTRY_CSV + f".tmp.{os.getpid()}"
    with open(tmp_c, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for e in reg["entries"]:
            w.writerow({k: e.get(k, "") for k in fields})
    os.replace(tmp_c, REGISTRY_CSV)


def is_year_validated(exp_dir, year):
    vf = os.path.join(exp_dir, "validated", f"VALIDATED_{year}.json")
    rst = os.path.join(exp_dir, "restarts", f"LIS_RST_NOAHMP401_{year + 1}01010000.d01.nc")
    return os.path.exists(vf) and os.path.exists(rst)


def build_year_config_and_job(scheme, phase, year, force=False):
    opt_run = SCHEME_OPT[scheme]
    exp_dir = os.path.join(H83_ROOT, f"{'SPINUP' if phase == 'spinup' else 'OPL'}_{scheme}_{'2005_2015' if phase == 'spinup' else '2016_2020'}")
    for sub in ["generated/configs", "generated/jobs", "logs", "restarts", "validated", f"output/{year}"]:
        os.makedirs(os.path.join(exp_dir, sub), exist_ok=True)
    log_dir = os.path.join(exp_dir, "logs", str(year))
    os.makedirs(log_dir, exist_ok=True)

    next_year = year + 1
    rst_in_name = f"LIS_RST_NOAHMP401_{year}01010000.d01.nc"
    if phase == "spinup" and year == 2005:
        start_mode = "coldstart"
        rst_param = "none"
    else:
        start_mode = "restart"
        if phase == "opl" and year == 2016:
            rst_param = os.path.join(H83_ROOT, f"SPINUP_{scheme}_2005_2015/restarts", rst_in_name)
        else:
            rst_param = os.path.join(exp_dir, "restarts", rst_in_name)

    with open(TEMPLATE, "r") as f:
        cfg = f.read()
    repl = {
        "__START_MODE__": start_mode,
        "__START_YEAR__": str(year),
        "__START_MONTH__": "01",
        "__START_DAY__": "01",
        "__END_YEAR__": str(next_year),
        "__END_MONTH__": "01",
        "__END_DAY__": "01",
        "__RESTART_FILE__": rst_param,
        "__OUTPUT_DIR__": os.path.join(exp_dir, "output", str(year)),
        "__DIAGNOSTIC_OUT__": os.path.join(log_dir, f"lislog_{scheme}_{year}"),
        "__OPT_RUN__": str(opt_run),
        "__RST_INTERVAL__": "1yr" if phase == "spinup" else "1mo",
    }
    for k, v in repl.items():
        cfg = cfg.replace(k, v)

    cfg_out = os.path.join(exp_dir, "generated/configs", f"lis_{scheme}_{phase}_{year}.config")
    with open(cfg_out, "w") as f:
        f.write(cfg)

    short_s = {"R2_SIMTOP": "R2", "R3_SCHAAKE96": "R3", "R4_BATS": "R4"}[scheme]
    jname = f"h83_{short_s}_{phase[:2]}_{year}"
    job_out = os.path.join(exp_dir, "generated/jobs", f"job_{scheme}_{phase}_{year}.sh")

    rst_check_block = ""
    if start_mode == "restart":
        rst_check_block = f"""
if [ ! -f "{rst_param}" ]; then
    echo "[ERR] Restart d'entree introuvable: {rst_param}" >&2
    exit 1
fi
"""

    job_txt = f"""#!/bin/bash
#SBATCH --job-name={jname}
#SBATCH --output={log_dir}/slurm_{scheme}_{year}_%j.out
#SBATCH --error={log_dir}/slurm_{scheme}_{year}_%j.err
#SBATCH --time=06:00:00
#SBATCH --account=empowermed-ahl6xm8o7mg-DEFAULT-CPU
#SBATCH --nodes=1
#SBATCH --ntasks=32
#SBATCH --cpus-per-task=1

set -eo pipefail
cd {PROJECT_ROOT}
source arch/arch_toubkal.env
set -u
export OMP_NUM_THREADS=1

# Anti-ecrasement: ne jamais ecraser une annee deja validee
if [ -f "{exp_dir}/validated/VALIDATED_{year}.json" ] && [ -f "{exp_dir}/restarts/LIS_RST_NOAHMP401_{next_year}01010000.d01.nc" ]; then
    echo "[SKIP] Annee {year} deja validee pour {scheme}. Sortie propre (0)."
    exit 0
fi
{rst_check_block}
echo "=== H8.3 {scheme} {phase} {year} ({start_mode}) Job $SLURM_JOB_ID debut: $(date) ==="
/usr/bin/time -v mpirun -np 32 ./src/lisf/lis/LIS -f "{cfg_out}"
echo "=== H8.3 {scheme} {phase} {year} LIS fin: $(date) ==="

# Controle automatique strict (completude, zero-NaN, unicite/integrite/timestamp restart, copie atomique)
{PYTHON_BIN} "{VAL_YEAR_PY}" \\
    --scheme "{scheme}" \\
    --phase "{phase}" \\
    --year {year} \\
    --exp-dir "{exp_dir}" \\
    --job-id "${{SLURM_JOB_ID:-LOCAL}}"
echo "=== H8.3 {scheme} {phase} {year} VALIDE: $(date) ==="
"""
    with open(job_out, "w") as f:
        f.write(job_txt)
    os.chmod(job_out, 0o755)
    return jname, cfg_out, job_out, exp_dir


def build_spinup_gate_job(scheme):
    exp_dir = os.path.join(H83_ROOT, f"SPINUP_{scheme}_2005_2015")
    log_dir = os.path.join(exp_dir, "logs", "gate")
    os.makedirs(log_dir, exist_ok=True)
    short_s = {"R2_SIMTOP": "R2", "R3_SCHAAKE96": "R3", "R4_BATS": "R4"}[scheme]
    jname = f"h83_{short_s}_sp_gate"
    job_out = os.path.join(exp_dir, "generated/jobs", f"job_{scheme}_spinup_gate.sh")
    job_txt = f"""#!/bin/bash
#SBATCH --job-name={jname}
#SBATCH --output={log_dir}/slurm_{scheme}_gate_%j.out
#SBATCH --error={log_dir}/slurm_{scheme}_gate_%j.err
#SBATCH --time=00:20:00
#SBATCH --account=empowermed-ahl6xm8o7mg-DEFAULT-CPU
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=2
#SBATCH --mem=4G

set -euo pipefail
cd {PROJECT_ROOT}
echo "=== H8.3 SPINUP GATE {scheme} Job $SLURM_JOB_ID debut: $(date) ==="
{PYTHON_BIN} "{VAL_SPIN_PY}" --scheme "{scheme}"
echo "=== H8.3 SPINUP GATE {scheme} PASS: $(date) ==="
"""
    with open(job_out, "w") as f:
        f.write(job_txt)
    os.chmod(job_out, 0o755)
    return jname, job_out, exp_dir


def submit_sbatch(job_script, dep_job_id=None):
    cmd = ["sbatch", "--parsable"]
    if dep_job_id:
        cmd.append(f"--dependency=afterok:{dep_job_id}")
    cmd.append(job_script)
    out = subprocess.check_output(cmd, text=True).strip()
    return out.split(";")[0]


def main():
    ap = argparse.ArgumentParser(description="H8.3 hardened SLURM afterok chain orchestrator")
    ap.add_argument("--scheme", required=True, choices=list(SCHEME_OPT.keys()))
    ap.add_argument("--full-chain", action="store_true", help="Build/submit 2005-2015 spinup + gate + 2016-2020 OPL")
    ap.add_argument("--spinup-only", action="store_true", help="Build/submit 2005-2015 spinup + gate only")
    ap.add_argument("--submit", action="store_true", help="Submit jobs to SLURM with --dependency=afterok")
    ap.add_argument("--skip-preflight", action="store_true")
    args = ap.parse_args()

    if not (args.full_chain or args.spinup_only):
        args.full_chain = True

    if not args.skip_preflight:
        preflight_check()

    active_jobs = get_active_slurm_jobs() if args.submit else {}
    reg = load_registry()

    # Build ordered list of chain steps
    steps = []
    for yr in range(2005, 2016):
        steps.append(("spinup", str(yr)))
    steps.append(("gate", "spinup_gate"))
    if args.full_chain and not args.spinup_only:
        for yr in range(2016, 2021):
            steps.append(("opl", str(yr)))

    prev_jid = None
    submitted_count = 0
    for phase, step in steps:
        if phase == "gate":
            jname, job_out, exp_dir = build_spinup_gate_job(args.scheme)
            cfg_out = "N/A"
            gate_file = os.path.join(exp_dir, "validated/SPINUP_GATE_SUMMARY.json")
            already_done = os.path.exists(gate_file) and json.load(open(gate_file)).get("status") == "PASS"
        else:
            yr = int(step)
            jname, cfg_out, job_out, exp_dir = build_year_config_and_job(args.scheme, phase, yr)
            already_done = is_year_validated(exp_dir, yr)

        if already_done:
            print(f"  [ALREADY VALIDATED] {args.scheme} {phase:6s} {step} -> skipped (resume safe)", flush=True)
            continue

        if args.submit:
            if jname in active_jobs:
                ex_jid, ex_st = active_jobs[jname]
                print(f"  [DUPLICATE GUARD] {jname} deja actif en SLURM (Job {ex_jid}, {ex_st}) -> reutilise comme dependance!", flush=True)
                prev_jid = ex_jid
                continue
            jid = submit_sbatch(job_out, dep_job_id=prev_jid)
            dep_str = f"afterok:{prev_jid}" if prev_jid else "NONE"
            print(f"  [SUBMITTED] {jname:16s} | JobID={jid} | dep={dep_str}", flush=True)
            reg["entries"].append({
                "scheme": args.scheme,
                "phase": phase,
                "step": step,
                "job_name": jname,
                "job_id": jid,
                "dependency": dep_str,
                "status": "SUBMITTED",
                "submitted_at": dt.datetime.now().isoformat(timespec="seconds"),
                "config_path": os.path.relpath(cfg_out, PROJECT_ROOT) if cfg_out != "N/A" else "N/A",
                "job_script": os.path.relpath(job_out, PROJECT_ROOT),
                "output_dir": os.path.relpath(exp_dir, PROJECT_ROOT),
            })
            prev_jid = jid
            submitted_count += 1
        else:
            print(f"  [GENERATED] {jname:16s} | {os.path.relpath(job_out, PROJECT_ROOT)}", flush=True)

    if args.submit:
        save_registry(reg)
        print(f"[DONE] {args.scheme}: {submitted_count} jobs soumis et enregistres dans {REGISTRY_CSV}", flush=True)
    else:
        print(f"[DRY-RUN GENERATED] {args.scheme}: configs/jobs prets (non soumis).", flush=True)


if __name__ == "__main__":
    main()
