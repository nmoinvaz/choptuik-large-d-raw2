#!/bin/bash
# usage: run_dense.sh LIST P  (lines: solution file); rings with 52 x 41 starts, writes csv/dense/<name>_d52.csv, P at a time
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
S=/home/nathan/Worktrees/choptuik-large-d/ringsup/solver/newmath/light_rays_higher.py
cd ~/Source/out-ringsup; mkdir -p csv/dense
cat "$1" | xargs -P "$2" -L 1 bash -c 'n=$(basename $1 .npz); nice -n 10 ~/Source/venv-1326n/bin/python -u '$S' rings $1 --solution=$0 --gx=52 --gy=41 --out=csv/dense/${n}_d52.csv > csv/dense/${n}_d52.log 2>&1'
