#!/bin/bash
# usage: rings_run.sh CSV D1 D2 ... ; ring net search of each D's table (G1) into CSV (makes the table from r8/r11 when missing)
O=/home/nathan/Source/out-six_low
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 FLOW_REPO=/home/nathan/Worktrees/choptuik-large-d/six_low FLOW_STATES=$O/in/states
PY=/home/nathan/Source/venv-1326s5/bin/python; R=$FLOW_REPO/solver/newmath/flow_rings.py
csv=$1; shift
for d in "$@"; do
  t=$O/rings/s6_${d}_G1.npz
  [ -f $t ] || { f=$O/r8/s6_${d}_G1.txt; [ -f $f ] || f=$O/r11/s6_${d}_G1.txt; [ -f $f ] || f=$O/r16/s6_${d}_G1.txt; nice -n 10 $PY $R table $f $t > $O/rings/table_$d.log 2>&1; }
  nice -n 10 $PY $R ring $t --csv=$csv --append > $O/rings/net_$d.log 2>&1; echo "$d rc=$?"
done
