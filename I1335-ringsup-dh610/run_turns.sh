#!/bin/bash
# usage: run_turns.sh LIST P  (lines: solution file); writes csv/turns/<name>.csv and .log with light_rays_check.py turns, P at a time
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
S=/home/nathan/Worktrees/choptuik-large-d/ringsup/solver/newmath/light_rays_check.py
cd ~/Source/out-ringsup; mkdir -p csv/turns
cat "$1" | xargs -P "$2" -L 1 bash -c 'n=$(basename $1 .npz); [ -s csv/turns/$n.csv ] || nice -n 10 ~/Source/venv-1326n/bin/python -u '$S' turns $1 --out=csv/turns/$n.csv > csv/turns/$n.log 2>&1'
