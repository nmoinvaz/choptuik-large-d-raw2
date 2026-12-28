#!/bin/zsh
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd ~/wwavelow/solver/inner_conv; S=~/inlowrot
for b in 0.05 0.1; do for nx in 28 32 36 40; do
  echo "== D 4 Nx $nx M 12 beta $b"; nice -n 10 ~/venv/bin/python mode_wave_grid2.py zero $S/d4hm_D4.0000_M96.npz --Nx=$nx --M=12 --beta=$b | grep -E "odd|backg" | cut -c1-200
  nice -n 10 ~/venv/bin/python mode_wave_grid2.py bgcheck $S/d4hm_D4.0000_M96.npz --Nx=$nx --beta=$b | cut -c1-200
done; done
