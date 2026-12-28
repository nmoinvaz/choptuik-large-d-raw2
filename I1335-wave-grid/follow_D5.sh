#!/bin/zsh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wwavelow/solver/inner_conv; S=~/inlowrot
for tg in "0.1226+0.2755j" "0.145+0.668j" "0.103+1.768j" "0.6475+1.286j"; do
  echo "== target $tg (D 5, tensor l 2)"
  nice -n 10 ~/venv/bin/python mode_wave_grid2.py scan tensor 2 $S/lift1231_D5.0000_M96.npz --M=12 --betas=0.3,0.4 --Nxs=18,20,22,24,26 --nev=4 --target=$tg | cut -c1-150
  nice -n 10 ~/venv/bin/python mode_wave_grid2.py scan tensor 2 $S/lift1231_D5.0000_M96.npz --M=16 --betas=0.3 --Nxs=20,22,24 --nev=4 --target=$tg | cut -c1-150
done
