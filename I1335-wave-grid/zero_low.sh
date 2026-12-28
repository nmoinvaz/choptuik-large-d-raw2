#!/bin/zsh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wwavelow/solver/inner_conv; S=~/inlowrot
for cfg in "lift1231_D5.0000_M96 5" "d4hm_D4.0000_M96 4"; do
  for sz in "24 12 0.1" "22 12 0.1" "24 8 0.1" "24 12 0.2"; do set -- ${=cfg} ${=sz}
    echo "== D $2 Nx $3 M $4 beta $5"
    nice -n 10 ~/venv/bin/python mode_wave_grid2.py zero $S/$1.npz --Nx=$3 --M=$4 --beta=$5; echo "exit $?"
  done
done
