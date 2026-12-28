#!/bin/bash
P=~/wpitchfork/solver/newmath/winding_pitchfork.py
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for st in $1; do
  date -u +"%H:%M $(basename $st) window"
  nice -n 10 ~/venv/bin/python $P window $st --box=36:17 --a=-1.5 --b=0.5 --h=0.5 --csv=$HOME/outpitchfork/windows/windows.csv
done
date -u +"%H:%M done"
