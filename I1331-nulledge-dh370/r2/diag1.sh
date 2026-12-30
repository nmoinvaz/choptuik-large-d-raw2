#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter
export PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
R=/home/nathan/Source/out-nulledge/r2
nice -n 10 $PY near_null_edge.py run s1:c:1 1280 $R/p9909_N1280.jsonl -9.9091e-6 > $R/p9909_N1280.log 2>&1
echo done > $R/diag1.done
