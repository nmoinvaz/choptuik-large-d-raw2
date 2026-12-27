#!/bin/bash
# usage: run_walk3.sh LOG D STATE,STATE... M N   (one point; the walk gets 2 h, each solve is watched for 40 min)
set -u
L=$1; shift
export RAYON_NUM_THREADS=3 OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3
ulimit -v 12000000
cd /home/nathan/Source/raw-s4log/I1326-s4log-dh610
exec nice -n 8 timeout 7200 /home/nathan/Source/venv-1326n/bin/python /home/nathan/Source/choptuik-s4log/solver/inner_conv/log_colloc.py walk st/s4 "$1" "$2" "$3" "$4" --uend=1.3 --aim=1e-7 > "$L" 2>&1
