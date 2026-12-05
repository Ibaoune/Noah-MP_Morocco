#!/bin/bash
#SBATCH --job-name=h83_remap
#SBATCH --account=empowermed-ahl6xm8o7mg-DEFAULT-CPU
#SBATCH --nodes=1
#SBATCH --ntasks=16
#SBATCH --time=04:00:00
#SBATCH --chdir=/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco
#SBATCH --output=experiments/NorthMor/h8_3_multiyear_ref/routing/logs/slurm_remap_%j.out
#SBATCH --error=experiments/NorthMor/h8_3_multiyear_ref/routing/logs/slurm_remap_%j.err
set -eo pipefail
cd /home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco
/home/mohammad.elaabaribao/.conda/envs/postproc_env/bin/python experiments/NorthMor/h8_3_multiyear_ref/scripts/h8_3_prepare_routing.py remap
