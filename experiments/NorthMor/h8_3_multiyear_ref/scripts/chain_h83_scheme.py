#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
H8.3 — Daisy-chaining orchestrator for scheme-specific spin-ups (2005-2015)
and multi-year Open-Loop reference runs (2016-2020) for R2_SIMTOP, R3_SCHAAKE96, R4_BATS.

Usage (dry-run to generate & verify configs/jobs without submitting):
  python3 experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py \
      --scheme R2_SIMTOP --phase spinup --current-date 2005-01-01

Usage (launch autonomous SLURM daisy-chain):
  python3 experiments/NorthMor/h8_3_multiyear_ref/scripts/chain_h83_scheme.py \
      --scheme R2_SIMTOP --phase spinup --current-date 2005-01-01 --submit
"""

import argparse
import os
import sys
import subprocess
from datetime import datetime
from dateutil.relativedelta import relativedelta

PROJECT_ROOT = "/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco"
H83_ROOT = os.path.join(PROJECT_ROOT, "experiments/NorthMor/h8_3_multiyear_ref")
TEMPLATE = os.path.join(H83_ROOT, "templates/lis_h83_noahmp.config.template")

SCHEME_OPT = {
    "R2_SIMTOP": 2,
    "R3_SCHAAKE96": 3,
    "R4_BATS": 4,
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scheme", required=True, choices=list(SCHEME_OPT.keys()))
    ap.add_argument("--phase", required=True, choices=["spinup", "opl"])
    ap.add_argument("--current-date", required=True, help="YYYY-MM-DD")
    ap.add_argument("--submit", action="store_true")
    args = ap.parse_args()

    opt_run = SCHEME_OPT[args.scheme]
    cur_dt = datetime.strptime(args.current_date, "%Y-%m-%d")

    if args.phase == "spinup":
        g_start = datetime(2005, 1, 1)
        g_end = datetime(2016, 1, 1)
        step = relativedelta(years=1)
        rst_int = "1yr"
        exp_dir = os.path.join(H83_ROOT, f"SPINUP_{args.scheme}_2005_2015")
        label = cur_dt.strftime("%Y")
    else:
        g_start = datetime(2016, 1, 1)
        g_end = datetime(2021, 1, 1)
        step = relativedelta(years=1)
        rst_int = "1mo"
        exp_dir = os.path.join(H83_ROOT, f"OPL_{args.scheme}_2016_2020")
        label = cur_dt.strftime("%Y")

    if cur_dt >= g_end:
        print(f"[H8.3] {args.scheme} {args.phase}: end date {g_end:%Y-%m-%d} reached. Complete!")
        sys.exit(0)

    nxt_dt = min(cur_dt + step, g_end)
    for sub in ["generated/configs", "generated/jobs", "logs", "restarts", f"output/{label}"]:
        os.makedirs(os.path.join(exp_dir, sub), exist_ok=True)

    rst_name = f"LIS_RST_NOAHMP401_{cur_dt:%Y%m%d}0000.d01.nc"
    if args.phase == "spinup" and cur_dt == g_start:
        start_mode = "coldstart"
        rst_param = "none"
    else:
        start_mode = "restart"
        if args.phase == "opl" and cur_dt == g_start:
            rst_param = os.path.join(H83_ROOT, f"SPINUP_{args.scheme}_2005_2015/restarts", rst_name)
        else:
            rst_param = os.path.join(exp_dir, "restarts", rst_name)
        if args.submit and not os.path.exists(rst_param):
            print(f"[ERR] Missing required restart file: {rst_param}")
            sys.exit(1)

    with open(TEMPLATE, "r") as f:
        cfg = f.read()

    cfg_out = os.path.join(exp_dir, "generated/configs", f"lis_{args.scheme}_{args.phase}_{label}.config")
    log_dir = os.path.join(exp_dir, "logs", label)
    os.makedirs(log_dir, exist_ok=True)
    repl = {
        "__START_MODE__": start_mode,
        "__START_YEAR__": cur_dt.strftime("%Y"),
        "__START_MONTH__": cur_dt.strftime("%m"),
        "__START_DAY__": cur_dt.strftime("%d"),
        "__END_YEAR__": nxt_dt.strftime("%Y"),
        "__END_MONTH__": nxt_dt.strftime("%m"),
        "__END_DAY__": nxt_dt.strftime("%d"),
        "__RESTART_FILE__": rst_param,
        "__OUTPUT_DIR__": os.path.join(exp_dir, "output", label),
        "__DIAGNOSTIC_OUT__": os.path.join(log_dir, f"lislog_{args.scheme}_{label}"),
        "__OPT_RUN__": str(opt_run),
        "__RST_INTERVAL__": rst_int,
    }
    for k, v in repl.items():
        cfg = cfg.replace(k, v)
    with open(cfg_out, "w") as f:
        f.write(cfg)

    exp_end_rst = f"LIS_RST_NOAHMP401_{nxt_dt:%Y%m%d}0000.d01.nc"
    if nxt_dt < g_end:
        next_cmd = (f"python3 {H83_ROOT}/scripts/chain_h83_scheme.py "
                    f"--scheme {args.scheme} --phase {args.phase} --current-date {nxt_dt:%Y-%m-%d} --submit")
    elif args.phase == "spinup":
        next_cmd = (f"python3 {H83_ROOT}/scripts/chain_h83_scheme.py "
                    f"--scheme {args.scheme} --phase opl --current-date 2016-01-01 --submit")
    else:
        next_cmd = f'echo "[H8.3] {args.scheme} 2005-2020 full chain COMPLETED!"'

    job_out = os.path.join(exp_dir, "generated/jobs", f"job_{args.scheme}_{args.phase}_{label}.sh")
    job_txt = f"""#!/bin/bash
#SBATCH --job-name=h83_{args.scheme[:6]}_{label}
#SBATCH --output={log_dir}/slurm_{args.scheme}_{label}_%j.out
#SBATCH --error={log_dir}/slurm_{args.scheme}_{label}_%j.err
#SBATCH --time=08:00:00
#SBATCH --account=empowermed-ahl6xm8o7mg-DEFAULT-CPU
#SBATCH --nodes=1
#SBATCH --ntasks=32

set -e
cd {PROJECT_ROOT}
source arch/arch_toubkal.env
export OMP_NUM_THREADS=1

echo "=== H8.3 {args.scheme} {args.phase} {label} ({start_mode}) start: $(date) ==="
/usr/bin/time -v mpirun -np 32 ./src/lisf/lis/LIS -f {cfg_out}
echo "=== H8.3 {args.scheme} {args.phase} {label} end: $(date) ==="

RST_SRC=$(find {exp_dir}/output/{label}/SURFACEMODEL -name "{exp_end_rst}" | head -n 1)
if [ -n "$RST_SRC" ] && [ -f "$RST_SRC" ]; then
    cp "$RST_SRC" {exp_dir}/restarts/
    echo "[OK] Restart archived: $RST_SRC"
else
    echo "[ERR] Expected restart {exp_end_rst} missing!"
    exit 1
fi

{next_cmd}
"""
    with open(job_out, "w") as f:
        f.write(job_txt)
    os.chmod(job_out, 0o755)
    print(f"[OK] Generated {cfg_out} & {job_out}")
    if args.submit:
        subprocess.run(["sbatch", job_out], check=True)


if __name__ == "__main__":
    main()
