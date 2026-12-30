#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
nice -n 10 $PY $S scan FIXED:s1:a:1:0.1 640 -0.0005 0.0007 9 FIXED_a_N640_fine.jsonl 2 > FIXED_a_N640_fine.log 2>&1
echo done > scan4.done
