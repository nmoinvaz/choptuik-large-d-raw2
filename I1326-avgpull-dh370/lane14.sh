#!/bin/bash
# lane14.sh   H = 0 root of k = 6 at four blocks
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/avgpull/solver/newmath
S=/home/nathan/Source/out-avgpull/in/I1326-slopeproof-sprite/states/n6.txt
O=/home/nathan/Source/out-avgpull/r14
PY=/home/nathan/Source/venv-1326k/bin/python
for b in 50:15 60:17 70:19 80:21; do
  IFS=: read J M <<< "$b"
  nice -n 10 $PY pull_average.py roots $S --J=$J --M=$M --H=0 "--shifts=0.10,1.23" --reach=0.3 --csv=$O/n6_H0_roots.csv > $O/n6_H0_roots_J${J}M${M}.log 2>&1 < /dev/null
done
