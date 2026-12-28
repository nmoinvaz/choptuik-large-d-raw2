#!/bin/bash
# the interval just right of the pole at L = -1: the rate of solution 1 reaches it near D = 50
P=~/wpitchfork/solver/newmath/winding_pitchfork.py
OUT=~/outpitchfork/scans; mkdir -p $OUT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for st in $1; do
  date -u +"%H:%M $(basename $st) near the pole"
  nice -n 10 ~/venv/bin/python $P scan $st --box=36:17 --shift=1 --lo=-0.995 --hi=-0.85 --step=0.005 --csv=$OUT/scans_pole.csv
  nice -n 10 ~/venv/bin/python $P scan $st --box=44:17 --shift=1 --lo=-0.995 --hi=-0.85 --step=0.005 --csv=$OUT/scans_pole.csv
done
date -u +"%H:%M done"
