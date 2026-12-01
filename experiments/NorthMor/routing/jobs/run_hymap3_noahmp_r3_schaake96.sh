#!/bin/bash
#SBATCH --job-name=h3_r3
#SBATCH --account=empowermed-ahl6xm8o7mg-DEFAULT-CPU
#SBATCH --nodes=1
#SBATCH --ntasks=16
#SBATCH --cpus-per-task=1
#SBATCH --time=01:00:00
#SBATCH --chdir=/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco
#SBATCH --output=experiments/NorthMor/routing/logs/slurm_hymap3_noahmp_r3_schaake96_%j.out
#SBATCH --error=experiments/NorthMor/routing/logs/slurm_hymap3_noahmp_r3_schaake96_%j.err

set -e
cd /home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco

source arch/arch_toubkal.env
export OMP_NUM_THREADS=1

CONFIG="experiments/NorthMor/routing/configs/lis_hymap3_noahmp_r3_schaake96.config"
LOG_DIR="experiments/NorthMor/routing/logs"
OUT_DIR="experiments/NorthMor/routing/output/hymap3_noahmp_r3_schaake96"
mkdir -p "${LOG_DIR}" "${OUT_DIR}"

echo "=== Lancement H3 : H3-R3-SCHAAKE96 (HyMAP-3 standard, linres=0, Schaake96) ==="
echo "Date debut : $(date)"
echo "Config     : ${CONFIG}"
echo "Nodes      : ${SLURM_NNODES}, Tasks : ${SLURM_NTASKS}"

/usr/bin/time -v mpirun -np 16 ./src/lisf/lis/LIS -f "${CONFIG}"

echo "Date fin   : $(date)"
echo "Code retour: $?"
echo "=== Fin H3 : H3-R3-SCHAAKE96 (HyMAP-3 standard, linres=0, Schaake96) ==="
