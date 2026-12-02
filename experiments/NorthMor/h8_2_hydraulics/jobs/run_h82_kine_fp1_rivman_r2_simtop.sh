#!/bin/bash
#SBATCH --job-name=h82_kine_fp1_riv
#SBATCH --account=empowermed-ahl6xm8o7mg-DEFAULT-CPU
#SBATCH --nodes=1
#SBATCH --ntasks=16
#SBATCH --cpus-per-task=1
#SBATCH --time=01:00:00
#SBATCH --chdir=/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco
#SBATCH --output=/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco/experiments/NorthMor/h8_2_hydraulics/logs/slurm_h82_kine_fp1_rivman_r2_simtop_%j.out
#SBATCH --error=/home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco/experiments/NorthMor/h8_2_hydraulics/logs/slurm_h82_kine_fp1_rivman_r2_simtop_%j.err

set -e
cd /home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco
source arch/arch_toubkal.env
export OMP_NUM_THREADS=1
mkdir -p /home/mohammad.elaabaribao/lustre/empowermed-ahl6xm8o7mg/users/mohammad.elaabaribao/NoahMP_Morocco/experiments/NorthMor/h8_2_hydraulics/logs experiments/NorthMor/routing/output/h82_kine_fp1_rivman_r2_simtop

echo "=== H8.2-C Wave2 h82_kine_fp1_rivman_r2_simtop debut: $(date) ==="
/usr/bin/time -v mpirun -np 16 ./src/lisf/lis/LIS -f "experiments/NorthMor/h8_2_hydraulics/configs/lis_h82_kine_fp1_rivman_r2_simtop.config"
echo "=== H8.2-C Wave2 h82_kine_fp1_rivman_r2_simtop fin: $(date) ==="
