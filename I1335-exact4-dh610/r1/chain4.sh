#!/bin/bash
# D 4 orbit on [-0.25, 1.05], raised in degree; h 0.003
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326n/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/exact4/solver/rt/cone_orbit.py
prev=orb4_n30.npz
for n in 30 50 80 120; do
  nice -n 10 $PY $S --start $prev --n $n --sb 1.05 --h 0.003 --out w4_n$n.npz > w4_n$n.log 2>&1
  prev=w4_n$n.npz
done
echo done > chain4.done
