#!/bin/bash
# every 64-point value of solution 3 from D 9.1 to 4.34 on 96 points; end nodes for mu 0.129 (D 9.1) to 0.195, inner ones between those of the earlier solves
cd ~/Source/out-rt3fine || exit 1; rm -f end2; PY=~/Source/venv-1336dd/bin/python; L=~/Worktrees/choptuik-large-d/wholed3/solver/rt/rt_low.py; X=~/Source/out-rt3low/rtl10; N=0.04,0.13,0.23,0.33,0.43,0.53,0.63,0.73,0.83,0.915
f() { O=$1; shift; $PY -B $L fine s3 3 "$@" --exe=$X --threads=3 --nodes=$N > $O.log 2>&1; }
f a 4.34 4.4 4.45 4.5 4.55 4.7 4.85 5 & f b 5.2 5.4 5.6 5.8 6 6.2 6.4 6.7 & f c 7 7.3 7.6 7.9 8.5 8.8 9.1 & wait
date -u +%H:%M > end2
