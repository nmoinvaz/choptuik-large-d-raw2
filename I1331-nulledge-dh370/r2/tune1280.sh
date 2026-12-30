#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter
export PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
R=/home/nathan/Source/out-nulledge/r2
nice -n 10 $PY near_null_edge.py tune s1:c:1 1280 -9.9091e-6 5e-6 1e-9 $R/s1c1_N1280_tune.jsonl 4 > $R/s1c1_N1280_tune.log 2>&1
echo done > $R/tune1280.done
