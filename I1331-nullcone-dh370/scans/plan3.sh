#!/bin/bash
export PYTHONPATH=/home/nathan/Worktrees/choptuik-large-d/nullcone/solver/matter OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-1326k/bin/python
O=$HOME/Source/out-nullcone/test
nice -n 10 $PY -m near_null scan s2:c:1 320 -1 0.2 25 $O/s2c1_N320_scan.jsonl 3 >> $O/s2c1_N320_scan.jsonl.log 2>&1
nice -n 10 $PY -m near_null scan s1:c:1 320 -0.3 0.3 25 $O/s1c1_N320_scan.jsonl 3 >> $O/s1c1_N320_scan.jsonl.log 2>&1
echo done > $O/plan3.done
