#!/bin/zsh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wwavelow/solver/inner_conv; S=~/inlowrot
for st in "up70_D67.7422 67.74" "up14_D60.0056 60.0056"; do
  set -- ${=st}
  for l in 2 3; do
    echo "== tensor l=$l D=$2 target -$l"; nice -n 10 ~/venv/bin/python mode_wave_grid2.py scan tensor $l $S/$1.npz --M=10 --betas=0.5,1 --Nxs=6,8,10 --nev=4 --target=-$l+0.01j | cut -c1-110
    echo "== tensor l=$l D=$2 M=14"; nice -n 10 ~/venv/bin/python mode_wave_grid2.py scan tensor $l $S/$1.npz --M=14 --betas=1 --Nxs=8,10 --nev=4 --target=-$l+0.01j | cut -c1-110
  done
done
