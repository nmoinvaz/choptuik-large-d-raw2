#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=/home/nathan/Worktrees/choptuik-large-d/arms/solver/inner_conv
S=/home/nathan/Source/out-arms/in/states
R=/home/nathan/Worktrees/choptuik-large-d/arms/solver/inner_conv/data/ladder_arms_apart.csv
cd /home/nathan/Source/out-arms/sq
for x in "8 a/t3/n8.txt" "12 up/n12.txt" "16 a/st/n16.txt" "20 b/up/n20.txt" "28 c/up/n28_M65.txt" "36 d/up/n36_M65.txt" "50 f/up/n50.txt" "75 g/up/n75_M65.txt"; do
  set -- $x
  /home/nathan/Source/venv-exb/bin/python sqrtlaw.py mode $1 $S/$2 --readings=$R
  echo "exit $? solution $1"
done
echo ALLDONE
