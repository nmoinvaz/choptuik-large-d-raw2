#!/bin/bash
# usage: run_rates.sh STATE GRID OUTSTEM   (K = 9 rates)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
W=/home/nathan/Worktrees/choptuik-large-d/decay1
nice -n 10 /home/nathan/Source/venv-1326k/bin/python $W/solver/newmath/growth_low_d.py rates "$1" 1 --grid="$2" --out="$3.csv" > "$3.log" 2>&1
