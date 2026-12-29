#!/bin/bash
# usage: offq.sh D TERM1 TERM2 ...
cd /home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath
D=$1; shift
for t in "$@"; do
  ~/Source/venv-1326n/bin/python mode_reaction.py pair 2 $D --J=60 --M=13 --harms=-1 --off=$t --steps=0,0.25,0.5,0.75,1 --out=$HOME/Source/out-reaction/pairs_off_s2.csv > ~/Source/out-reaction/pairoff_s2_${D}_$t.log 2>&1
done
