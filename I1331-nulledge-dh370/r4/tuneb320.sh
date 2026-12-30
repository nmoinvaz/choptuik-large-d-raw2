#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
nice -n 10 $PY $S tune s2:b:0 320 1e-7 1e-6 1e-13 s2b0_N320_tuneb.jsonl 2 > s2b0_N320_tuneb.log 2>&1
echo done > tuneb320.done
