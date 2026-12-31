#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath
PY=/home/nathan/Source/venv-1326s5/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_D4.0000_M96.npz
for cmd in "plumbing $S --J=4 --N=24" "plumbing $S --J=4 --N=24 --mutate=scramble" "constraints $S --J=6 --N=48 --b=0.01 --mutate=notie"; do
  echo "== $cmd"
  nice -n 10 $PY -u size_colloc.py $cmd 2>&1 | tail -4
  echo "exit ${PIPESTATUS[0]}"
done
