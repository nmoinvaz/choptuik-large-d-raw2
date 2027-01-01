#!/bin/bash
# NAME SHAPE: from the solution toward a single bump, as far as the three numbers can be solved at step 6
cd /Users/nathan/Worktrees/choptuik-large-d/wip-i1331-tune3 || exit 2
n=$1
B=WORK
common="--raw=$B/dd/I1331-cascade_dd-dh610 --out=$B/run"
export TUNE_PROCS=1
nice -n 10 /Users/nathan/Source/venv-1336dd/bin/python -u $B/verbose2.py solve ${n}_s --sol=2 --nk=3 --shape=$2 --eps=-0.0005 --knobs=strength,g5_20,g4_50 --T=6 $common || exit 1
nice -n 10 /Users/nathan/Source/venv-1336dd/bin/python -u $B/verbose2.py ramp $n --from=${n}_s --T=6 --to=-0.05,-0.1,-0.2,-0.4,-0.7,-1.0 --step=-0.0005 --tol=5e-4 $common
