#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=~/wpitchfork/solver/newmath/winding_pitchfork.py
mkdir -p ~/outpitchfork/mult
for item in "$@"; do
  IFS=: read s J M <<< "$item"
  date -u +"%H:%M multiplicity s$s J$J M$M"
  nice -n 10 ~/venv/bin/python $P multiplicity ~/inpitch/law_states/n$s.txt --J=$J --M=$M --list=$HOME/outpitchfork/spec/s$s/spectrum_J${J}_M${M}.json --csv=$HOME/outpitchfork/mult/mult.csv > ~/outpitchfork/mult/n${s}_J${J}_M${M}.log 2>&1
  echo "exit $? s$s"
done
