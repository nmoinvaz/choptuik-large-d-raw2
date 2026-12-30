#!/bin/bash
# lane2.sh OUTDIR STATE K J M GUESS HLIST
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/avgpull/solver/newmath
nice -n 10 /home/nathan/Source/venv-1326k/bin/python pull_average.py harmonics $2 --J=$4 --M=$5 --guess=$6 --H=$7 --csv=$1/n$3_J$4M$5.csv > $1/n$3_J$4M$5.log 2>&1 < /dev/null
