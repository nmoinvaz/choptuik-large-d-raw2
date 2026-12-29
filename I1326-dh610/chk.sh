#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath
for m in "" --mutate=mom --mutate=sign --mutate=gauge --mutate=nog; do
  ~/Source/venv-1326n/bin/python mode_reaction.py check $m > ~/Source/out-reaction/check_${m#--mutate=}.log 2>&1
  echo "check $m exit $?" >> ~/Source/out-reaction/check_exits.txt
done
