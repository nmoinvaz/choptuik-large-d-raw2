#!/bin/bash
# the damped ring search of ring_map.py on solution 1 near D 3, one process a state: run_s1pairs.sh OUTDIR D...
. D:/choptuik-ringswing-out/tools/env.sh
D=$1; shift
mkdir -p "$D"
cd D:/choptuik-ringswing || exit 1
for d in "$@"; do
  timeout 3000 nice -n 10 "$PY" solver/newmath/ring_map.py pairs "$OUT/bg/s1low/s1_${d}_nq128.npz" --solution=1 --xmin=0.005 --nx=56 --csv="$D/s1_$d.csv" > "$D/s1_$d.log" 2>&1 &
done
wait
grep -h " net: \| carried" "$D"/s1_*.log
date -u '+%Y-%m-%d %H:%M'
