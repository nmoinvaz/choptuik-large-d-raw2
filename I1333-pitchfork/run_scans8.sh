#!/bin/bash
# the rate left of the pole at L = -1, refined by secants (the sign bisection is good to about 1e-3 at D <= 200)
P=~/wpitchfork/solver/newmath/winding_pitchfork.py
OUT=~/outpitchfork/scans; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for st in $1; do
  for box in 36:17 44:17; do
    date -u +"%H:%M $(basename $st) box $box refined"
    nice -n 10 ~/venv/bin/python $P scan $st --box=$box --shift=1 --lo=-1.95 --hi=-1.05 --step=0.05 --csv=$OUT/scans_refined.csv
  done
done
date -u +"%H:%M done"
