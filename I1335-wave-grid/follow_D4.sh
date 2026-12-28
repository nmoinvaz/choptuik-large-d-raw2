#!/bin/zsh
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
cd ~/wwavelow/solver/inner_conv; S=~/inlowrot
for tg in "0.4847+0.6178j" "0.5717+1.6755j"; do
  echo "== target $tg (D 4, vector l 2, M 24, beta 0.1)"
  nice -n 10 ~/venv/bin/python mode_wave_grid2.py scan vector 2 $S/d4hm_D4.0000_M96.npz --M=24 --betas=0.1 --Nxs=28,30,32,34,36,38 --nev=4 --target=$tg | cut -c1-150
done
