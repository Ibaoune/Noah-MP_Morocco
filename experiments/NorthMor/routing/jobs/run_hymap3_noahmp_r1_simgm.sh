#!/bin/bash
#SBATCH --job-name=h3_r1
#SBATCH --account=empowermed-ahl6xm8o7mg-DEFAULT-CPU
#SBATCH --nodes=1
#SBATCH --ntasks=16
#SBATCH --cpus-per-task=1
#SBATCH --time=01:00:00
#SBATCH --chdir=/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco
#SBATCH --output=experiments/NorthMor/routing/logs/slurm_hymap3_noahmp_r1_simgm_%j.out
#SBATCH --error=experiments/NorthMor/routing/logs/slurm_hymap3_noahmp_r1_simgm_%j.err

set -e
cd /home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco

source arch/arch_toubkal.env
export OMP_NUM_THREADS=1

CONFIG="experiments/NorthMor/routing/configs/lis_hymap3_noahmp_r1_simgm.config"
LOG_DIR="experiments/NorthMor/routing/logs"
OUT_DIR="experiments/NorthMor/routing/output/hymap3_noahmp_r1_simgm"
mkdir -p "${LOG_DIR}" "${OUT_DIR}"

# NOTE H3 : NE PAS SOUMETTRE PAR DEFAUT.
# Identite bit-a-bit confirmee entre OL_R1_SIMGM et H3-STD (benchmark_h2_hymap3_standard).
# H3-STD est reutilise directement pour R1 ; ce script n'est conserve que pour controle optionnel.
echo "=== Lancement H3 (Controle optionnel) : H3-R1-SIMGM (HyMAP-3 standard, linres=0, SIMGM) ==="
echo "Date debut : $(date)"
echo "Config     : ${CONFIG}"
echo "Nodes      : ${SLURM_NNODES}, Tasks : ${SLURM_NTASKS}"

/usr/bin/time -v mpirun -np 16 ./src/lisf/lis/LIS -f "${CONFIG}"

echo "Date fin   : $(date)"
echo "Code retour: $?"
echo "=== Fin H3 (Controle optionnel) : H3-R1-SIMGM (HyMAP-3 standard, linres=0, SIMGM) ==="
