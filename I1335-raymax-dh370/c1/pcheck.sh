#!/bin/bash
# pstarcheck of the collapse program: normal run (exit 0) and --mutate=drop (exit 1)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
M=/home/nathan/Source/out-raymax; cd /home/nathan/Worktrees/choptuik-large-d/raymax
PY=/home/nathan/Source/venv-1336dd/bin/python
nice -n 10 $PY solver/newmath/turns_collapse.py pstarcheck --bin=$M/nc/null_collapse_raymax2 --work=$M/c1/pc_ok > $M/c1/pc_ok.log 2>&1; echo "ok exit $?" >> $M/c1/pc.txt
nice -n 10 $PY solver/newmath/turns_collapse.py pstarcheck --bin=$M/nc/null_collapse_raymax2 --work=$M/c1/pc_drop --mutate=drop > $M/c1/pc_drop.log 2>&1; echo "drop exit $?" >> $M/c1/pc.txt
