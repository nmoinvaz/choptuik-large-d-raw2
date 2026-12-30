#!/bin/sh
cd /Users/nathan/Source/out-low4
export PYTHONPATH=/Users/nathan/Worktrees/choptuik-large-d/low4/solver/rt OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 2 /Users/nathan/Source/venv-1326k/bin/python rt_low.py nodes s4walk 4 "$@" --exe=./rtl10 --threads=1
