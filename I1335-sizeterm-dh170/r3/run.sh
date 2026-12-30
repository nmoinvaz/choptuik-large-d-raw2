#!/bin/bash
cd /home/nathan/Source/choptuik-large-d
PY=/home/nathan/Source/venv-1326s5/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/sizeterm/solver/newmath/size_term.py
O=/home/nathan/Source/out-sizeterm/r3
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for J in 6 8 12 16; do nice -n 10 $PY $S rate 2 $J >> $O/rates.log 2>&1; done
for N in 16 24 32 48 64 96; do nice -n 10 $PY $S eig 2 6 $N 0.04 0.007+0.539j >> $O/rates.log 2>&1; done
for N in 24 32 40; do nice -n 10 $PY $S eig 2 12 $N 0.04 -0.017+0.537j >> $O/rates.log 2>&1; done
echo done >> $O/rates.log
