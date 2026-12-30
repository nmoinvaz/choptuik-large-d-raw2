#!/bin/bash
# dd1.sh ROUND TAG BASE LO HI CONE TOL [extra args]: one double-double bisection with the fixed cone
R=$1; T=$2; B=$3; LO=$4; HI=$5; CONE=$6; TOL=$7; shift 7
cd /home/nathan/Source/out-cutpick; mkdir -p $R
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /home/nathan/Source/venv-1336dd/bin/python \
  /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py fix $B $LO $HI \
  --in=/home/nathan/Source/out-cutpick/in/cone --cone=$CONE --cache=/home/nathan/Source/out-cutpick/cache \
  --dd=1 --floor=1 --procs=4 --tol=$TOL "$@" > $R/${B%.txt}_$T.log 2>&1
echo "$T rc $? $(date -u +%H:%M)" >> $R/done.log
