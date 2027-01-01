#!/bin/sh
# run_bg.sh NAME NT NQ: sample in/rts/NAME.rts into r1/bg<NT> and check the four background equations
PY=/Users/nathan/Source/venv-1328s4/bin/python
OUT=/Users/nathan/Source/out-sph4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Worktrees/choptuik-large-d/sph4/solver/newmath || exit 2
mkdir -p "$OUT/r1/bg$2"
date -u '+%Y-%m-%d %H:%M:%S start'
/usr/bin/time -l nice -n 10 $PY nonspherical_second.py sample "$OUT/in/rts/$1.rts" --out="$OUT/r1/bg$2" --nt=$2 --Nq=$3
echo "sample exit $?"
nice -n 10 $PY nonspherical_second.py sw bg "$OUT/r1/bg$2/${1}_nq$3.npz"
echo "bg exit $?"
date -u '+%Y-%m-%d %H:%M:%S end'
