#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath
S=$HOME/Source/out-fintones/states/s2_D18.058_M33_J200_a0.08.txt
~/Source/venv-1326n/bin/python mode_reaction.py rates $S --D=18.058 --J=60 --M=13 --lam=1.86260,3.13351,3.46549,1.06129+1.92519j --scale=1 --off=dw
