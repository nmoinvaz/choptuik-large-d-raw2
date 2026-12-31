#!/bin/bash
# the last pairs (m = 0) by higher orders of the average: run_lastorders.sh OUTDIR
. D:/choptuik-ringswing-out/tools/env.sh
export PY S BG
export D=$1
mkdir -p "$D"
cd "$OUT" || exit 1
printf '%s\n' 1last 2last 3last |
  nice -n 10 xargs -P 3 -I{} bash -c 'timeout 2400 "$PY" "$S" resonant --pairs={} --order=2,3,4,5,6 --bg="$BG" --ends=r4/ring_resonance_ends.csv --out="$D/last_{}.csv" > "$D/last_{}.log" 2>&1; echo {} exit $?'
date -u '+%Y-%m-%d %H:%M'
