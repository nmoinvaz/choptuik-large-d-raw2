#!/bin/bash
# ray64.sh ROUND BASE LO HI: the ray stage in float64, 4 processes
cd /home/nathan/Source/out-cutpick || exit 1
R=$1; B=$2; mkdir -p $R
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /home/nathan/Source/venv-1326k/bin/python -B /home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py ray $B $3 $4 --in=/home/nathan/Source/out-cutpick/in/cone --out=$R --floor=1 --procs=4 --tol=1e-10 > $R/${B%.txt}_ray.log 2>&1
echo "${B%.txt} rc $? $(date -u +%H:%M)" >> $R/done.log
