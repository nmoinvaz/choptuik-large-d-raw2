#!/bin/bash
# one echo job: TAG HALVES BG
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/raymax/solver/newmath
nice -n 10 /home/nathan/Source/venv-1336dd/bin/python turns_collapse.py echo "$3" --halves=$2 --rand=2000 --naim=481 --out=/home/nathan/Source/out-raymax/r3/echo_$1.csv > /home/nathan/Source/out-raymax/r3/echo_$1.log 2>&1
echo "$1 exit $?" >> /home/nathan/Source/out-raymax/r3/done.txt
