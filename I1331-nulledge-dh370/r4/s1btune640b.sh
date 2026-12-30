#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
nice -n 10 $PY $S tune s1:b:1 640 3e-6 1e-5 1e-12 s1b1_N640_tuneb.jsonl 2 > s1b1_N640_tuneb.log 2>&1
echo done > s1btune640b.done
