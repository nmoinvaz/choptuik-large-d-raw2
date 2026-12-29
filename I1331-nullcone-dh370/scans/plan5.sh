#!/bin/bash
export PYTHONPATH=/home/nathan/Worktrees/choptuik-large-d/nullcone/solver/matter OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-1326k/bin/python
O=$HOME/Source/out-nullcone/test
t() { nice -n 10 $PY -m near_null tune "$1" "$2" "$3" "$4" 1e-9 "$O/tune/$5.jsonl" 3 > "$O/tune/$5.log" 2>&1; }
t s2:c:1 640 -0.2 -0.1 s2c1_N640 &
t s1:c:1 640 -0.002 0 s1c1_N640 &
wait
echo done > $O/plan5.done
