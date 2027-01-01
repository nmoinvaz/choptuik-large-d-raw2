#!/bin/bash
# conv.sh NPZ OUT.rts: the log-grid state on 96 points and the nodes of solution 5
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
W=/home/nathan/Worktrees/choptuik-large-d/s6low/solver
export PYTHONPATH=$W/rt:$W/inner_conv
exec nice -n 10 /usr/bin/time -v /home/nathan/Source/venv-1326k/bin/python $W/rt/log_to_rt.py "$1" "$2" --M=96 --nodes=0.042,0.165,0.28,0.385,0.49,0.595,0.7,0.81,0.915 > "${2%.rts}.log" 2>&1
