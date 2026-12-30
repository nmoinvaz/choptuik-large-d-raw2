#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
nice -n 10 $PY $S scan s2:a:1 640 -0.06 0.03 37 s2a1_N640_scan.jsonl 2 > s2a1_N640_scan.log 2>&1
echo done > s2scan640.done
