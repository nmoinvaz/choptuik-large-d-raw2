#!/bin/bash
# solution 2: the second echoing solution (rho 0.0361)
P=~/wpitchfork/solver/newmath/winding_pitchfork.py
OUT=~/outpitchfork/scans; mkdir -p $OUT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for st in $1; do
  name=$(basename $st .npz)
  date -u +"%H:%M $name opposite parity, three intervals"
  for iv in "-0.95 2.95 0.1" "-1.95 -1.05 0.05" "-2.95 -2.05 0.05"; do
    set -- $iv
    nice -n 10 ~/venv/bin/python $P scan $st --box=36:17 --rho=0.0361 --shift=1 --lo=$1 --hi=$2 --step=$3 --csv=$OUT/scans_sol2.csv
  done
  date -u +"%H:%M $name control"
  nice -n 10 ~/venv/bin/python $P scan $st --box=36:17 --rho=0.0361 --shift=0 --lo=-0.45 --hi=3.45 --step=0.1 --csv=$OUT/scans_sol2.csv
done
date -u +"%H:%M done"
