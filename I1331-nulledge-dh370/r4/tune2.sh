#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
nice -n 10 $PY $S tune FIXED:s1:a:1:0.1 320 5e-5 2.5e-4 1e-8 FIXED_a_N320_tune2.jsonl 2 > FIXED_a_N320_tune2.log 2>&1
echo done > tune2.done
