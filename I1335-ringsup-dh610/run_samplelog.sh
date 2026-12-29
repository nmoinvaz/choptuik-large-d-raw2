#!/bin/bash
# usage: run_samplelog.sh LOG STATE.npz ...   samples each log-radius state into bg_log (one process, one thread)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
W=/home/nathan/Worktrees/choptuik-large-d/ringsup/solver/newmath
cd ~/Source/out-ringsup
LOG=$1; shift
for f in "$@"; do nice -n 10 ~/Source/venv-1326n/bin/python -u $W/light_rays_higher.py samplelog "$f" --out=bg_log --cache=cache --over=2 >> "$LOG" 2>&1; done
echo done >> "$LOG"
