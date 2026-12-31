#!/bin/bash
# every control of turns_collapse.py in one place: plain run exits 0, mutated run exits 1; output in ctl/ctl.txt
cd /home/nathan/Worktrees/choptuik-large-d/raymax
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1336dd/bin/python
T=solver/newmath/turns_collapse.py
M=/home/nathan/Source/out-raymax
B5=$M/bg/lift1231_D5.0000_M128_nq240.npz
O=$M/ctl/ctl.txt
: > $O
run(){ lab="$1"; shift; out=$(nice -n 10 "$@" 2>&1); rc=$?; ln=$(echo "$out" | grep -E '^FAIL' | head -1); [ -n "$ln" ] || ln=$(echo "$out" | grep -E '^(ok|LOWER)' | tail -1); echo "$lab: exit $rc :: $(echo "$ln" | cut -c1-220)" >> $O; }
run "flat" $PY $T flat
run "flat --mutate=twice" $PY $T flat --mutate=twice
run "echo D5" $PY $T echo $B5 --halves=8 --rand=50 --naim=41 --out=$M/ctl/echo5.csv
run "echo D5 --mutate=twice" $PY $T echo $B5 --halves=8 --rand=50 --naim=41 --out=$M/ctl/echo5_twice.csv --mutate=twice
run "halves" $PY $T halves $M/r3/echo_B_5.csv --bgdir=$M/bg --out=$M/ctl/halves5.csv --halves=8
run "halves --mutate=twice" $PY $T halves $M/r3/echo_B_5.csv --bgdir=$M/bg --out=$M/ctl/halves5_twice.csv --halves=8 --mutate=twice
run "compare" $PY $T compare --out=$M/ctl/compare.csv
run "compare --mutate=shift" $PY $T compare --out=$M/ctl/compare_shift.csv --mutate=shift
run "echotable" $PY $T echotable $M/r3 --out=$M/ctl/echotable.csv
run "echotable --mutate=shift" $PY $T echotable $M/r3 --out=$M/ctl/echotable_shift.csv --mutate=shift
run "replaysum" $PY $T replaysum solver/newmath/turns_collapse_replay.csv
run "replaysum --mutate=shift" $PY $T replaysum solver/newmath/turns_collapse_replay.csv --mutate=shift
