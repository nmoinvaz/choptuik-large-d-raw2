#!/bin/bash
# lane13.sh   roots of the cut pencil, k = 6 at (60, 17): control at H = all, then H = 0
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/avgpull/solver/newmath
S=/home/nathan/Source/out-avgpull/in/I1326-slopeproof-sprite/states/n6.txt
O=/home/nathan/Source/out-avgpull/r13
PY=/home/nathan/Source/venv-1326k/bin/python
nice -n 10 $PY pull_average.py roots $S --J=60 --M=17 --H=all "--shifts=2.1018,1.0982" --csv=$O/n6_all_roots_J60M17.csv > $O/n6_all_roots.log 2>&1 < /dev/null
nice -n 10 $PY pull_average.py roots $S --J=60 --M=17 --H=0 "--shifts=2.1426,1.1678;0.101,1.228" --csv=$O/n6_H0_roots_J60M17.csv > $O/n6_H0_roots.log 2>&1 < /dev/null
