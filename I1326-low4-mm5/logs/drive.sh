#!/bin/sh
cd /Users/nathan/Source/out-low4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
exec nice -n 10 /Users/nathan/Source/venv-1326k/bin/python /Users/nathan/Worktrees/choptuik-large-d/low4/solver/rt/rt_low.py "$@" --exe=./rtm.sh
