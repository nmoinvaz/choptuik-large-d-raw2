#!/bin/bash
# the resonant normal form for the three further pairs: run_normal.sh OUTDIR EXTRA...
. D:/choptuik-ringswing-out/tools/env.sh
export PY S BG
export D=$1
shift
export EXTRA="$*"
mkdir -p "$D"
cd D:/choptuik-ringswing || exit 1
printf '%s\n' 2second 3third 3second |
  nice -n 10 xargs -P 3 -I{} bash -c 'timeout 2400 "$PY" "$S" normal --pairs={} --bg="$BG" --ends=solver/newmath/ring_resonance_ends.csv $EXTRA --out="$D/normal_{}.csv" > "$D/normal_{}.log" 2>&1; echo {} exit $?'
date -u '+%Y-%m-%d %H:%M'
