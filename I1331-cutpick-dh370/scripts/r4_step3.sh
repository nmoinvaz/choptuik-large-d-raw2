#!/bin/bash
# step3.sh ROUND: bisection of the aimed edge's critical strength, double-double, side = first peak off .0545 by more than 2 %
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; mkdir -p $R
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /home/nathan/Source/venv-1336dd/bin/python -B \
  /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py fix s1_c_2.txt 3.5e-11 4.5e-11 \
  --in=in/cone --cone=cone_s1_c_2_r3.json --cache=cache --dd=1 --floor=1 --procs=4 --maxn=900000 --end=30 \
  --aim=1 --aimfrom=3 --ref=.0545 --band=.02 --limit=5e-12 --tol=1e-20 > $R/s1_c_2_aim3.log 2>&1
echo "step3 rc $? $(date -u +%H:%M)" >> $R/done.log
