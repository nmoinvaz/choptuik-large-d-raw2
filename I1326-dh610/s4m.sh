#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath
S=$HOME/Source/out-fintones/states/s4_D30.5369_M41_J200_a0.07.txt
for M in 13 21; do
  echo "== M $M"
  /usr/bin/time -v ~/Source/venv-1326n/bin/python mode_reaction.py rates $S --D=30.5369 --J=110 --M=$M --lam=1.3895 --scale=1 2>&1 | grep -E "mode rate|Maximum res|Elapsed"
done
