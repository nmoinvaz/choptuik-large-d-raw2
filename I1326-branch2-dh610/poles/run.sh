#!/bin/bash
# usage: run.sh M J K1 K2 ...
cd /home/nathan/Worktrees/choptuik-large-d/branch2/solver/inner_conv
M=$1; J=$2; shift 2
for k in "$@"; do
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 /home/nathan/Source/venv-1326n/bin/python second_branch.py scan /home/nathan/Source/out-branch2/r5/tr13_30.npz --M=$M --J=$J --a=0.1 --k=$k --csv=/home/nathan/Source/out-branch2/r6/poles_M${M}_J${J}.csv --samples=/home/nathan/Source/out-branch2/r6/samples_M${M}_J${J}_k${k}.json
done
