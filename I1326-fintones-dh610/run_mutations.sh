#!/bin/bash
# runs check and each --mutate= control; writes check_summary.txt
cd ~/Worktrees/choptuik-large-d/fintones/solver/newmath
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=~/Source/venv-1326n/bin/python
O=~/Source/out-fintones
: > $O/check_summary.txt
for m in none c1 half sign ecoef e0 shift twin chain arbe omega; do
  a=; [ $m != none ] && a=--mutate=$m
  nice -n 10 $P mode_tones_finite.py check $a > $O/check_$m.log 2>&1
  rc=$?
  echo "$m rc=$rc pass=$(grep -c ' PASS ' $O/check_$m.log) fail=$(grep -c ' FAIL ' $O/check_$m.log)" >> $O/check_summary.txt
done
