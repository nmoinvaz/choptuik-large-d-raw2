#!/bin/bash
# lane16.sh   k = 10 at H = 2, 0 at (96, 23)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/avgpull/solver/newmath
O=/home/nathan/Source/out-avgpull/r16
mkdir -p $O
nice -n 10 /home/nathan/Source/venv-1326k/bin/python pull_average.py harmonics /home/nathan/Source/out-avgpull/in/law/x/cnt2/n10.txt --J=96 --M=23 --H=2,0 --csv=$O/n10_H20_J96M23.csv > $O/n10_H20_J96M23.log 2>&1 < /dev/null
