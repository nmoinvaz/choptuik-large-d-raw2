#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath
for m in "" --mutate=gauge --mutate=noeps; do
  ~/Source/venv-1326n/bin/python mode_reaction.py check --rates $m > ~/Source/out-reaction/checkr_${m#--mutate=}.log 2>&1
  echo "check --rates $m exit $?" >> ~/Source/out-reaction/checkr_exits.txt
done
