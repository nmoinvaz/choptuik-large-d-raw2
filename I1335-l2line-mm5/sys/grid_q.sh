#!/bin/zsh
# grid_q.sh NAME N XMAX M SHIFT   one run of grid_mp.py on grid/NAME_N<N>.npz, from solver/inner_conv
cd /Users/nathan/Worktrees/choptuik-large-d/l2line/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PREC=192 CLS=even CUT=0.75 XMAX=$3
G=/Users/nathan/Worktrees/choptuik-large-d-raw2/l2line/I1335-l2line-mm5/grid
/usr/bin/time -l nice -n 10 ~/Source/venv-1326k/bin/python -B $G/grid_mp.py run 2 $G/$1_N$2.npz $2 $4 3 $G/$1_N$2_M$4.csv "$5" > $G/$1_N$2_M$4.log 2>&1
echo "exit $?" >> $G/$1_N$2_M$4.log
