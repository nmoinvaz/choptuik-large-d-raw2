#!/bin/bash
# runs every check of the task with its controls; one line per command: exit code and the decisive line
O=/home/nathan/Source/out-six_low
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 FLOW_REPO=/home/nathan/Worktrees/choptuik-large-d/six_low FLOW_STATES=$O/in/states
PY=/home/nathan/Source/venv-1326s5/bin/python; N=$FLOW_REPO/solver/newmath
T=$O/five_raw/I1326-five_low-dh370/met/s4_3.9_G1.npz
run() { out=$(nice -n 10 "$@" 2>&1); rc=$?; echo "rc=$rc | ${*: -3} | $(echo "$out" | grep -E 'ok|FAIL|FAILED|PASS|passed|^all|6 of 6|5 of 6' | tail -n1 | cut -c1-150)"; }
cd $N
run $PY flow_rings.py selftest
run $PY flow_rings.py selftest --mutate=angle
run $PY flow_rings.py selftest --mutate=clock
run $PY flow_rings.py validate $T
run $PY flow_rings.py validate $T --mutate=angle
run $PY flow_ends_sixth.py fit
for m in pair power trace grid; do run $PY flow_ends_sixth.py fit --mutate=$m; done
run $PY flow_ends_sixth.py plot --check
run $PY flow_ends_sixth.py plot --check --mutate=drop
