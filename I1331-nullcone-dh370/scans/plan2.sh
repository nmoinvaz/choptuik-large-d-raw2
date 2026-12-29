#!/bin/bash
# control tunes and the wide solution 1 bump b scan; 3 processes at a time
export PYTHONPATH=/home/nathan/Worktrees/choptuik-large-d/nullcone/solver/matter OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-1326k/bin/python
O=$HOME/Source/out-nullcone/test
nice -n 10 $PY -m near_null tune s1:a:1 640 0.1 0.3 1e-9 $O/tune/s1a1_N640.jsonl 3 > $O/tune/s1a1_N640.log 2>&1
nice -n 10 $PY -m near_null scan s1:b:1 320 -4 4 33 $O/s1b1_N320_wide.jsonl 3 >> $O/s1b1_N320_wide.jsonl.log 2>&1
nice -n 10 $PY -m near_null tune s1:a:1 320 0.3 0.4 1e-9 $O/tune/s1a1_N320.jsonl 3 > $O/tune/s1a1_N320.log 2>&1
echo done > $O/plan2.done
