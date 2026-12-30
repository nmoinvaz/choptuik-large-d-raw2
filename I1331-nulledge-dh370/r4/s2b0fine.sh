#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
nice -n 10 $PY $S scan s2:b:0 320 -0.015 0.015 41 s2b0_N320_fine.jsonl 2 > s2b0_N320_fine.log 2>&1
echo done > s2b0fine.done
