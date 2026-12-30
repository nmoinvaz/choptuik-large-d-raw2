#!/bin/bash
# lane15.sh PAIR RE IM   one pair of k = 6 at (80, 21)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/avgpull/solver/newmath
O=/home/nathan/Source/out-avgpull/r15
mkdir -p $O
nice -n 10 /home/nathan/Source/venv-1326k/bin/python pull_average.py harmonics /home/nathan/Source/out-avgpull/in/I1326-slopeproof-sprite/states/n6.txt --J=80 --M=21 --H=all,12,8,0 --guess=$2,$3 --tol=0.02 --csv=$O/n6_pair$1_J80M21.csv > $O/n6_pair$1_J80M21.log 2>&1 < /dev/null
