#!/bin/bash
# usage: run_rings.sh LIST  (lines: solution file); writes csv/rings_<name>.csv, PROCS at a time (default 3)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
S=/home/nathan/Worktrees/choptuik-large-d/ringsup/solver/newmath/light_rays_higher.py
cd ~/Source/out-ringsup; mkdir -p csv/rings
cat "$1" | xargs -P ${PROCS:-3} -L 1 bash -c 'n=$(basename $1 .npz); nice -n 10 ~/Source/venv-1326n/bin/python -u '$S' rings $1 --solution=$0 --out=csv/rings/$n.csv > csv/rings/$n.log 2>&1'
