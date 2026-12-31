#!/bin/bash
# tune_aim.sh ROUND: bisection of solution 1's strength with the edge aimed anew from the third crossing, double-double
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; mkdir -p $R
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B \
  /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py fix s1_c_2.txt 0 1e-9 \
  --in=in/cone --cone=cone_s1_c_2_r3.json --cache=cache --dd=1 --floor=1 --procs=4 --maxn=900000 --end=30 \
  --aim=1 --aimfrom=3 --tol=1e-17 > $R/s1_c_2_aim3.log 2>&1
echo "aim3 rc $? $(date -u +%H:%M)" >> $R/done.log
