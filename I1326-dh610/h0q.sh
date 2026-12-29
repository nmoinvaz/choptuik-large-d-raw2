#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath
~/Source/venv-1326n/bin/python mode_reaction.py pair 2 20.4744 --J=60 --M=13 --harms=0,4 --steps=0,0.5,0.7,0.8,0.9,0.95,1 --out=$HOME/Source/out-reaction/pairs_fine_s2.csv > ~/Source/out-reaction/pair_s2_20.4744_h0,4_fine.log 2>&1
