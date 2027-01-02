#!/bin/bash
R=/home/nathan/Source/out-exmat
W=/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt
PY=/home/nathan/Source/venv-1236/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 DD_MODE=default
cd $R/r7
nice -n 10 $PY $W/cone_matrix_dd.py chain --mode default --gdir $R/r1/groups --cdir $R/r7/chain_def --G 280 > chain_def.log 2>&1 || exit 1
nice -n 10 $PY $W/cone_matrix_dd.py normcheck --cdir $R/r7/chain_def > normcheck_def.log 2>&1
nice -n 10 $PY $W/cone_matrix_dd.py sweep --mode default --orbit $R/r1/orbit/orbit.npz --float $R/in/I1326-exist2/s2_n80_h3.npz --gdir $R/r1/groups --cdir $R/r7/chain_def --nc 550 --G 280 --k1 400 --procs 1 --bs 140 --out $R/r7/sw_def_b140 > sw_def_b140.log 2>&1
echo done
