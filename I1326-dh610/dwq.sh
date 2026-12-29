#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath
~/Source/venv-1326n/bin/python mode_reaction.py pair 2 20.4744 --J=60 --M=13 --harms=-1 --off=dw --steps=0,0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8,0.9,1 --out=$HOME/Source/out-reaction/pairs_off_fine_s2.csv > ~/Source/out-reaction/pairoff_s2_20.4744_dw_fine.log 2>&1
