#!/bin/bash
cd /Users/nathan/Worktrees/choptuik-large-d/wip-i1331-tune3 || exit 2
export TUNE_PROCS=1
B=WORK
for n in m1:1:0 m2:2:0,1; do IFS=: read name nk modes <<< "$n"
nice -n 10 /Users/nathan/Source/venv-1336dd/bin/python -u $B/verbose2.py solve $name --from=$name --sol=2 --nk=$nk --modes=$modes --shape=g0_10 --eps=0.005 --knobs=strength,g5_20,g4_50 --T=9,12,15,18,21 --raw=$B/dd/I1331-cascade_dd-dh610 --out=$B/run
done
