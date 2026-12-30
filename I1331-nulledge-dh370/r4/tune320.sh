#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
nice -n 10 $PY $S tune s2:a:0 320 -0.042 -0.04 1e-9 s2a0_N320_tuneA.jsonl 2 > s2a0_N320_tuneA.log 2>&1
nice -n 10 $PY $S tune s2:a:0 320 -0.004 -0.002 1e-9 s2a0_N320_tuneB.jsonl 2 > s2a0_N320_tuneB.log 2>&1
echo done > tune320.done
