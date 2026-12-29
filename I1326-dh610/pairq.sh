#!/bin/bash
# usage: pairq.sh SOL HARMS D1 D2 ...
cd /home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath
sol=$1; h=$2; shift; shift
for D in "$@"; do
  ~/Source/venv-1326n/bin/python mode_reaction.py pair $sol $D --J=60 --M=13 --harms=$h --steps=0,0.25,0.5,0.75,1 --out=$HOME/Source/out-reaction/pairs_s${sol}.csv > ~/Source/out-reaction/pair_s${sol}_${D}_h$h.log 2>&1
done
