#!/bin/bash
# usage: run_samplelog640.sh LOG STATE.npz ...   samples each log-radius state at 640 x nodes into bg_log640 (one process, one thread)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
W=/home/nathan/Worktrees/choptuik-large-d/ringsup/solver/newmath
cd ~/Source/out-ringsup
LOG=$1; shift
for f in "$@"; do nice -n 10 ~/Source/venv-1326n/bin/python -u $W/light_rays_higher.py samplelog "$f" --out=bg_log640 --cache=cache --over=2 --Nq=640 >> "$LOG" 2>&1; done
echo done >> "$LOG"
