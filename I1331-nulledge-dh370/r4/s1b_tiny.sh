#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
for pr in "-1e-4 1e-4" "-1e-5 1e-5" "-1e-6 1e-6" "-1e-7 1e-7" "-1e-8 1e-8"; do
  nice -n 10 $PY $S run s1:b:1 320 s1b1_N320_tiny.jsonl $pr >> s1b1_N320_tiny.log 2>&1
done
echo done > s1btiny.done
