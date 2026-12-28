#!/bin/bash
# usage: run_scans.sh "state1 state2 ..." 
S=~/inpitch/states
P=~/wpitchfork/solver/newmath/winding_pitchfork.py
OUT=~/outpitchfork/scans; mkdir -p $OUT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for st in $1; do
  for box in 36:17 44:17; do
    date -u +"%H:%M $st box $box opposite"
    nice -n 10 ~/venv/bin/python $P scan $S/$st.npz --box=$box --shift=1 --lo=-0.95 --hi=2.95 --step=0.05 --csv=$OUT/scans.csv
    nice -n 10 ~/venv/bin/python $P scan $S/$st.npz --box=$box --shift=1 --lo=-1.95 --hi=-1.05 --step=0.05 --csv=$OUT/scans.csv
  done
  date -u +"%H:%M $st control (solution's parity)"
  nice -n 10 ~/venv/bin/python $P scan $S/$st.npz --box=36:17 --shift=0 --lo=-0.45 --hi=2.95 --step=0.05 --csv=$OUT/scans.csv
done
date -u +"%H:%M done"
