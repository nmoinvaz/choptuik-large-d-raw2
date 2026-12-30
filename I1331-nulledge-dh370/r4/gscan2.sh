#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
nice -n 10 $PY $S scan gauss10 320 0.8404 0.8405 6 g10c_N320_scan.jsonl 2 > g10c_N320_scan.log 2>&1
echo done > gscan2.done
