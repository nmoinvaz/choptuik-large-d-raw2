#!/bin/bash
# usage: run1.sh K J
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd ~/Worktrees/choptuik-large-d/tones
nice -n 10 ~/Source/venv-1326s5/bin/python solver/newmath/mode_tones.py table ~/Source/out-tones/tabstates --solutions=$1 --J=$2 --out=~/Source/out-tones/tab/t$1.csv > ~/Source/out-tones/tab/t$1.log 2>&1
echo exit $? >> ~/Source/out-tones/tab/t$1.log
