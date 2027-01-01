#!/bin/bash
# one run of kink_evolve.py: queue.sh SOL S OUTER
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=/home/nathan/Source/venv-1326k/bin/python
K=/home/nathan/Worktrees/choptuik-large-d/i1326-kinkrate/solver/newmath/kinkrate/kink_evolve.py
cd /home/nathan/Source/out-kinkrate
nice -n 10 $P $K run in/s${1}_4.txt --s=$2 --turns=2 --outer=$3 --out=ev2/k_s${1}_s$2_o$3.csv > ev2/k_s${1}_s$2_o$3.log 2>&1
