#!/bin/sh
# run_checks.sh CHAIN: runs one chain of the null-cone checks and mutations, one line "exit CODE: command" each, in exits_CHAIN.log
W=/home/nathan/Worktrees/choptuik-large-d/nullcone/solver/matter
export PYTHONPATH=$W OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=$HOME/Source/venv-1326k/bin/python
V=$HOME/Source/out-nullcone/val
run() { echo "== $*" >> $LOG; nice -n 10 $PY $W/near_null.py "$@" > $LOG.tmp 2>&1; c=$?; tail -n 2 $LOG.tmp >> $LOG; echo "exit $c: near_null.py $*" >> $LOG; }
LOG=$HOME/Source/out-nullcone/exits_$1.log; : > $LOG
case $1 in
 A) run eqs; run eqs --mutate=ricci; run eqs --mutate=dr;;
 B) run eqs --mutate=gr; run eqs --mutate=wave; run score $V/free_s1_N640.jsonl $V/free_s2_N640.jsonl; run score --mutate=shift $V/free_s1_N640.jsonl $V/free_s2_N640.jsonl;;
 C) run selftest; for m in period order count gamma; do run selftest --mutate=$m; done; mkdir -p $V/cres_chk; run cres $V/cres_chk 40 80 160 320; run cres --mutate=same $V/cres_chk 40 80 160 320;;
esac
