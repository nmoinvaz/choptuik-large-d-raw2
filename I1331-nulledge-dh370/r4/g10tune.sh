#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
nice -n 10 $PY $S tune gauss10 320 0.84045093 0.84045103 1e-10 g10_N320_tune.jsonl 2 > g10_N320_tune.log 2>&1
echo done > g10tune.done
