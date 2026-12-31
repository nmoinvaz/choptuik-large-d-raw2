#!/bin/sh
# drive.sh rt_low.py's arguments: rt_low.py with the solver, one thread for the libraries
cd /Users/nathan/Source/out-low5 || exit 2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
exec nice -n 10 /Users/nathan/Source/venv-1336dd/bin/python /Users/nathan/Worktrees/choptuik-large-d/low5/solver/rt/rt_low.py "$@" --exe=./rtc2.sh
