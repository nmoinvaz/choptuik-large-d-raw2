#!/bin/bash
# resolution ladder: each stage starts from the previous stage's bracket widened by 20 times its width
export NUMBA_CACHE_DIR=/home/nathan/Source/out-decay1/ev/nbcache OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
PY=/home/nathan/Source/venv-i1080-numba/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/decay1/solver/newmath/decay1/collapse_d4.py
lo=0.185 hi=0.1857
for st in "3e-4 15e-3 10 2" "1e-4 5e-3 10 2" "4e-5 2e-3 10 2" "2e-5 1e-3 10 2"; do
  set -- $st
  nice -n 10 $PY -W ignore $S bisect $lo $hi --dx=$1 --Lg=$2 --rounds=$3 --procs=$4 --keep=1 --out=b1 > b1/stage_$1.log 2>&1
  br=$(grep "^bracket" b1/stage_$1.log | tr -d '[],' | awk '{print $2, $3}')
  set -- $br
  lo=$($PY -c "w=$2-$1; print(repr($1-20*w))"); hi=$($PY -c "w=$2-$1; print(repr($2+20*w))")
  echo "stage done: bracket $br -> next [$lo, $hi]"
done
