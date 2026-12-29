#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath
~/Source/venv-1326n/bin/python mode_reaction.py pair 2 20.4744 --J=60 --M=13 --harms=2 --mutate=avgc --steps=0,0.25,0.5,0.75,1 --out=$HOME/Source/out-reaction/pairs_mut_s2.csv > ~/Source/out-reaction/pairmut_avgc.log 2>&1
echo "pair --mutate=avgc exit $?" >> ~/Source/out-reaction/pairmut_exits.txt
