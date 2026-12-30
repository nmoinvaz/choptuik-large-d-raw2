#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NULL_BASE_DIR=/home/nathan/Source/out-nulledge/base NULL_BASE_K=16000
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
for c in 0 1; do
nice -n 10 $PY $S run s2:a:$c 640 s2a${c}_N640_K16000.jsonl -0.04 -0.001 >> s2a${c}_N640_K16000.log 2>&1
done
echo done > ktest.done
