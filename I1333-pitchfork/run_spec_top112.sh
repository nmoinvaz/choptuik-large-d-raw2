#!/bin/bash
# usage: run_spec.sh "sol:J:M sol:J:M ..." procs
cd ~/wpitchfork/solver/inner_conv
for item in $1; do
  IFS=: read s J M <<< "$item"
  out=~/outpitchfork/spec/s$s
  mkdir -p $out
  date -u +"%H:%M start s$s J$J M$M"
  OPENBLAS_NUM_THREADS=1 nice -n 10 ~/venv/bin/python mode_field.py spectrum ~/inpitch/law_states/n$s.txt --J=$J --M=$M --out=$out --line=-4.1 --top=1.12 --procs=$2 > $out/spectrum_J${J}_M${M}.log 2>&1
  echo "exit $? s$s J$J M$M"
done
