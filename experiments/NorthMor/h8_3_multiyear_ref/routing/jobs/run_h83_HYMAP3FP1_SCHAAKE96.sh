#!/bin/bash
#SBATCH --job-name=h83_HYMAP3FP1_SCHAAK
#SBATCH --account=empowermed-ahl6xm8o7mg-DEFAULT-CPU
#SBATCH --nodes=1
#SBATCH --ntasks=16
#SBATCH --cpus-per-task=1
#SBATCH --time=06:00:00
#SBATCH --chdir=/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco
#SBATCH --output=experiments/NorthMor/h8_3_multiyear_ref/routing/logs/slurm_h83_HYMAP3FP1_SCHAAKE96_%j.out
#SBATCH --error=experiments/NorthMor/h8_3_multiyear_ref/routing/logs/slurm_h83_HYMAP3FP1_SCHAAKE96_%j.err
set -eo pipefail
cd /home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco
source arch/arch_toubkal.env
set -u
export OMP_NUM_THREADS=1
mkdir -p experiments/NorthMor/routing/output/h83_HYMAP3FP1_SCHAAKE96
# anti-ecrasement : refuse de relancer si le restart final existe deja
if [ -f experiments/NorthMor/routing/output/h83_HYMAP3FP1_SCHAAKE96/ROUTING/202101/LIS_HIST_202101010000.d01.nc ]; then echo "[SKIP] deja complet"; exit 0; fi
/usr/bin/time -v mpirun -np 16 ./src/lisf/lis/LIS -f "experiments/NorthMor/h8_3_multiyear_ref/routing/configs/lis_h83_HYMAP3FP1_SCHAAKE96.config"
