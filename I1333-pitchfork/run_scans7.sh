#!/bin/bash
P=~/wpitchfork/solver/newmath/winding_pitchfork.py
OUT=~/outpitchfork/scans; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for st in $1; do
  date -u +"%H:%M $(basename $st) through the pole at L = -1"
  nice -n 10 ~/venv/bin/python $P scan $st --box=36:17 --shift=1 --lo=-1.4 --hi=-0.6 --step=0.0123 --depole --csv=$OUT/scans_depole.csv
  nice -n 10 ~/venv/bin/python $P scan $st --box=44:17 --shift=1 --lo=-1.4 --hi=-0.6 --step=0.0123 --depole --csv=$OUT/scans_depole.csv
done
date -u +"%H:%M done"
