#!/bin/bash
#SBATCH --job-name=h3_r2
#SBATCH --account=empowermed-ahl6xm8o7mg-DEFAULT-CPU
#SBATCH --nodes=1
#SBATCH --ntasks=16
#SBATCH --cpus-per-task=1
#SBATCH --time=01:00:00
#SBATCH --chdir=/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco
#SBATCH --output=experiments/NorthMor/routing/logs/slurm_hymap3_noahmp_r2_simtop_%j.out
#SBATCH --error=experiments/NorthMor/routing/logs/slurm_hymap3_noahmp_r2_simtop_%j.err

set -e
cd /home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco

source arch/arch_toubkal.env
export OMP_NUM_THREADS=1

CONFIG="experiments/NorthMor/routing/configs/lis_hymap3_noahmp_r2_simtop.config"
LOG_DIR="experiments/NorthMor/routing/logs"
OUT_DIR="experiments/NorthMor/routing/output/hymap3_noahmp_r2_simtop"
mkdir -p "${LOG_DIR}" "${OUT_DIR}"

echo "=== Lancement H3 : H3-R2-SIMTOP (HyMAP-3 standard, linres=0, SIMTOP) ==="
echo "Date debut : $(date)"
echo "Config     : ${CONFIG}"
echo "Nodes      : ${SLURM_NNODES}, Tasks : ${SLURM_NTASKS}"

/usr/bin/time -v mpirun -np 16 ./src/lisf/lis/LIS -f "${CONFIG}"

echo "Date fin   : $(date)"
echo "Code retour: $?"
echo "=== Fin H3 : H3-R2-SIMTOP (HyMAP-3 standard, linres=0, SIMTOP) ==="
