#!/bin/bash
# continue the n=50 orbit in D, interval [-0.25,1.05], h 0.003
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326n/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/exact4/solver/rt/cone_orbit.py
prev=w4_n50.npz
for D in 3.9 3.8 3.7 3.6 3.5 3.46; do
  nice -n 10 $PY -u $S --start $prev --D $D --n 50 --sb 1.05 --h 0.003 --out wD${D}_n50.npz > wD${D}_n50.log 2>&1
  if ! grep -q "^saved" wD${D}_n50.log; then echo "no save at D $D" > chainD.fail; exit 1; fi
  prev=wD${D}_n50.npz
done
echo done > chainD.done
