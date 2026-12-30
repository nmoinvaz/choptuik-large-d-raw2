#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter
export PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NULL_BASE_DIR=/home/nathan/Source/out-nulledge/base NULL_BASE_K=16000
PY=/home/nathan/Source/venv-1326k/bin/python
R=/home/nathan/Source/out-nulledge/r2
nice -n 10 $PY near_null_edge.py run s1:c:1 640 $R/K16000_N640.jsonl 0 -9.9091e-6 -5e-6 > $R/K16000_N640.log 2>&1
echo done > $R/diag2.done
