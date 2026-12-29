#!/bin/bash
# usage: run_dense.sh LIST P  (lines: solution file); rings with 104 x 81 starts, writes csv/dense/<name>_d104.csv, P at a time
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
S=/home/nathan/Worktrees/choptuik-large-d/ringsup/solver/newmath/light_rays_higher.py
cd ~/Source/out-ringsup; mkdir -p csv/dense
cat "$1" | xargs -P "$2" -L 1 bash -c 'n=$(basename $1 .npz); nice -n 10 ~/Source/venv-1326n/bin/python -u '$S' rings $1 --solution=$0 --gx=104 --gy=81 --out=csv/dense/${n}_d104.csv > csv/dense/${n}_d104.log 2>&1'
