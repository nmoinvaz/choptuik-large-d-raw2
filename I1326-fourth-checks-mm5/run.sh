#!/bin/bash
cd ~/Source/out-s4rev; export VECLIB_MAXIMUM_THREADS=1
O="--dps=45 --kc=300 --ks=300 --kt=160"
(nice -n 10 ~/Source/venv-1336dd/bin/python -B ~/Worktrees/choptuik-large-d/low4/solver/rt/review/rt_indep.py ~/Source/out-low4/s4walk/fine128b/4.rts $O --json=plain.json > plain.log 2>&1; echo "plain rc $?" >> rc.txt) &
(nice -n 10 ~/Source/venv-1336dd/bin/python -B ~/Worktrees/choptuik-large-d/low4/solver/rt/review/rt_indep.py ~/Source/out-low4/s4walk/fine128b/4.rts $O --mutate=mu --json=mu.json > mu.log 2>&1; echo "mu rc $?" >> rc.txt) &
wait; date -u +%H:%M > end
