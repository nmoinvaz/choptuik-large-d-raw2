#!/bin/bash
# the turning-frame folds of every pair: run_resonant.sh OUTDIR NJ
. D:/choptuik-ringswing-out/tools/env.sh
export PY S BG OUT
export D=$1 NJ=$2
mkdir -p "$D"
cd "$OUT" || exit 1
printf '%s\n' 1last 2second 2last 3third 3second 3last |
  nice -n 10 xargs -P 6 -I{} bash -c 'timeout 2400 "$PY" "$S" resonant --pairs={} --bg="$BG" --ends=r4/ring_resonance_ends.csv --nj=$NJ --out="$D/resonant_{}.csv" > "$D/resonant_{}.log" 2>&1; echo {} exit $?'
date -u '+%Y-%m-%d %H:%M'
