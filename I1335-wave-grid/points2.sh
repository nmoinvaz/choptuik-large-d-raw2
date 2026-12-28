#!/bin/zsh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wwavelow/solver/inner_conv; S=~/inlowrot
for cfg in "up_D10.0000 10" "lift1231_D6.0000_M96 6"; do
  set -- ${=cfg}
  echo "== D $2 zero --beta=0.3 --spectral=1"; nice -n 10 ~/venv/bin/python mode_wave_grid2.py zero $S/$1.npz --Nx=20 --M=12 --beta=0.3 --spectral=1 | grep -E "odd"
  echo "== D $2 scan tensor l=2 near -2 --beta=0.3 --spectral=1"; nice -n 10 ~/venv/bin/python mode_wave_grid2.py scan tensor 2 $S/$1.npz --M=12 --Nxs=18,20,22 --betas=0.3 --nev=4 --target=-2+0.01j --spectral=1 | cut -c1-160
done
