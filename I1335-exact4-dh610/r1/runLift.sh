#!/bin/bash
# one D: orbits at n = 30,40,60 from the n=50 orbit, then the lifted residual of n = 30,40,50,60 at degree 130
D=$1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326n/bin/python
R=/home/nathan/Worktrees/choptuik-large-d/exact4/solver/rt
if [ "$D" = 4.0 ]; then p=w4; else p=wD${D}; fi
for n in 30 40 60; do
  nice -n 10 $PY -u $R/cone_orbit.py --start ${p}_n50.npz --n $n --sb 1.05 --h 0.003 --out ${p}_n$n.npz > ${p}_n$n.log 2>&1
done
for n in 30 40 50 60; do
  nice -n 10 $PY -u $R/cone_closing.py ${p}_n$n.npz --h 0.003 --kmax 20 --k1 10 --skip_S --lift 130 --lift_only --csv lift.csv > lift_D${D}_n$n.log 2>&1
done
echo done > lift_D${D}.done
