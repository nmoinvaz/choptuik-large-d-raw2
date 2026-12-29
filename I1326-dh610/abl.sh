#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath
S=/home/nathan/Source/out-fintones/states/s2_D18.058_M33_J200_a0.08.txt
for a in "pz 1.55511" "f1 1.62741" "lop 1.71909+0.54133j" "dw 1.32539" "ze 1.46094"; do
  set -- $a
  echo "== off $1"
  ~/Source/venv-1326n/bin/python mode_reaction.py rates $S --D=18.058 --J=60 --M=17 --lam=$2 --scale=1 --off=$1 2>&1 | grep "mode rate"
done
