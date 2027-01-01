#!/bin/bash
# rows.sh LABEL   the shell rows of one table, one thread. LABEL is s<solution>_<D>_<grid>
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=/home/nathan/Source/out-shellD
K=${1#s}; K=${K%%_*}; G=${1##*_}
[ -s $O/rows/$1.txt ] && exit 0
nice -n 10 /home/nathan/Source/venv-1326k/bin/python /home/nathan/Worktrees/choptuik-large-d/shellD/solver/newmath/flow_shell.py row $O/tab/$1.npz --k=$K --grid=$G > $O/rows/$1.tmp 2> $O/logs/rows_$1.log && mv $O/rows/$1.tmp $O/rows/$1.txt
echo "$1 rc=$?"
