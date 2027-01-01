#!/bin/bash
# usage: rings_g2.sh CSV SOLDIR D1 D2 ... ; table and ring net search of each D's second-grid state (_G2) into CSV
O=/home/nathan/Source/out-six_low
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 FLOW_REPO=/home/nathan/Worktrees/choptuik-large-d/six_low FLOW_STATES=$O/in/states
PY=/home/nathan/Source/venv-1326s5/bin/python; R=$FLOW_REPO/solver/newmath/flow_rings.py
csv=$1; dir=$2; shift 2
for d in "$@"; do
  t=$O/rings/s6_${d}_G2.npz
  [ -f $t ] || nice -n 10 $PY $R table $dir/s6_${d}_G2.txt $t > $O/rings/table_${d}_G2.log 2>&1
  nice -n 10 $PY $R ring $t --csv=$csv --append > $O/rings/net_${d}_G2.log 2>&1; echo "$d rc=$?"
done
