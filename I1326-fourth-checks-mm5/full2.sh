#!/bin/bash
cd ~/Source/out-s4rev; export VECLIB_MAXIMUM_THREADS=1
nice -n 10 ~/Source/venv-1336dd/bin/python -u -B ~/Worktrees/choptuik-large-d/low4/solver/rt/review/rt_indep.py ~/Source/out-low4/s4walk/nodes128/4.rts --dps=45 --kc=300 --ks=300 --kt=160 > other.log 2>&1; echo "other rc $? $(date -u +%H:%M)" > endother
