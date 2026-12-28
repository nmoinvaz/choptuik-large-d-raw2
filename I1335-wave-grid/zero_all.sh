#!/bin/zsh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd ~/wwavelow/solver/inner_conv; S=~/inlowrot; R=~/outwavelow/I1335-wave-grid
for cfg in "up_D10.0000 10" "lift1231_D8.0000_M96 8" "lift1231_D6.0000_M96 6" "lift1231_D5.0000_M96 5" "d4hm_D4.0000_M96 4"; do
  set -- ${=cfg}
  for sz in "20 12 0.3" "18 12 0.3" "20 8 0.3"; do set -- ${=cfg} ${=sz}
    echo "== D $2 Nx $3 M $4 beta $5"
    nice -n 10 ~/venv/bin/python mode_wave_grid2.py zero $S/$1.npz --Nx=$3 --M=$4 --beta=$5; echo "exit $?"
  done
done
