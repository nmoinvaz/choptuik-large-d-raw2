#!/bin/bash
# one D: raise the n=50 orbit to n=80, then the closing quantities at kmax 75
D=$1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326n/bin/python
R=/home/nathan/Worktrees/choptuik-large-d/exact4/solver/rt
if [ "$D" = 4.0 ]; then src=w4_n50.npz; out=w4_n80.npz; else src=wD${D}_n50.npz; out=wD${D}_n80.npz; fi
if [ "$D" != 4.0 ]; then nice -n 10 $PY -u $R/cone_orbit.py --start $src --n 80 --sb 1.05 --h 0.003 --out $out > ${out%.npz}.log 2>&1; fi
nice -n 10 $PY -u $R/cone_closing.py $out --h 0.003 --kmax 75 --k1 40,45,50,55,60,65,70 --lift 130 --csv close_n80.csv > close_D${D}_n80.log 2>&1
echo done > D${D}_n80.done
