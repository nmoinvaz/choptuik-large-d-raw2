#!/bin/sh
# regenerate solver/newmath/reversal.csv from the documented commands; run from the worktree root
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=/Users/nathan/Source/venv-1326k/bin/python
R=$(cat /Users/nathan/Source/out-flip/dirs.head.txt)
for c in states inside cone center midwait; do echo "== $c"; nice -n 10 $P solver/newmath/reversal.py $c $R; echo "exit $?"; date -u; done
for c in limit rates counts plot; do echo "== $c"; nice -n 10 $P solver/newmath/reversal.py $c; echo "exit $?"; date -u; done
echo REGEN-DONE
