#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
nice -n 10 $PY $S scan FIXED:s1:b:1:0.1 320 -0.02 0.02 41 FIXED_s1_b_1_0.1_N320_scan.jsonl 2 > FIXED_s1_b_1_0.1_N320_scan.log 2>&1
echo done > fixb320.done
