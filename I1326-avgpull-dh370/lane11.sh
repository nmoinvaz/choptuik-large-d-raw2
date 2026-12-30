#!/bin/bash
# lane11.sh HLIST   k = 6 at (80, 21), --tol=0.01
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/avgpull/solver/newmath
nice -n 10 /home/nathan/Source/venv-1326k/bin/python pull_average.py harmonics /home/nathan/Source/out-avgpull/in/I1326-slopeproof-sprite/states/n6.txt --J=80 --M=21 --H=$1 --tol=0.01 --csv=/home/nathan/Source/out-avgpull/r11/n6_tol01_H$1.csv > /home/nathan/Source/out-avgpull/r11/n6_tol01_H$1.log 2>&1 < /dev/null
