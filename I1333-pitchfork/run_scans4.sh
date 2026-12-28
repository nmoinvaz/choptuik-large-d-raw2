#!/bin/bash
# usage: run_scans4.sh "states with the second box and control" "path ..."
P=~/wpitchfork/solver/newmath/winding_pitchfork.py
OUT=~/outpitchfork/scans; mkdir -p $OUT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for st in $2; do
  name=$(basename $st .npz)
  date -u +"%H:%M $name box 36:17 opposite"
  nice -n 10 ~/venv/bin/python $P scan $st --box=36:17 --shift=1 --lo=-0.95 --hi=2.95 --step=0.1 --csv=$OUT/scans.csv
  nice -n 10 ~/venv/bin/python $P scan $st --box=36:17 --shift=1 --lo=-1.95 --hi=-1.05 --step=0.05 --csv=$OUT/scans.csv
  case " $1 " in *" $name "*)
    date -u +"%H:%M $name box 44:17 opposite"
    nice -n 10 ~/venv/bin/python $P scan $st --box=44:17 --shift=1 --lo=-0.95 --hi=2.95 --step=0.1 --csv=$OUT/scans.csv
    nice -n 10 ~/venv/bin/python $P scan $st --box=44:17 --shift=1 --lo=-1.95 --hi=-1.05 --step=0.05 --csv=$OUT/scans.csv
    date -u +"%H:%M $name control (solution's parity)"
    nice -n 10 ~/venv/bin/python $P scan $st --box=36:17 --shift=0 --lo=-0.45 --hi=2.95 --step=0.1 --csv=$OUT/scans.csv;;
  esac
done
date -u +"%H:%M done"
