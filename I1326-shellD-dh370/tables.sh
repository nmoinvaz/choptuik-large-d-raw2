#!/bin/bash
# tables.sh LABEL PATH   one metric table of a solution (flow_rings.py table), one thread
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
W=/home/nathan/Worktrees/choptuik-large-d/shellD/solver/newmath; O=/home/nathan/Source/out-shellD
[ -f $O/tab/$1.npz ] && exit 0
nice -n 10 /home/nathan/Source/venv-1326k/bin/python $W/flow_rings.py table "$2" $O/tab/$1.npz > $O/logs/table_$1.log 2>&1
echo "$1 rc=$?"
