#!/bin/bash
# step 3 for every pair and family: run_ends.sh OUTDIR NPROC
. D:/choptuik-ringswing-out/tools/env.sh
export PY S BG
export D=$1
mkdir -p "$D"
cd "$OUT" || exit 1
for n in 1last 2second 2last 3third 3second 3last; do for f in mean inv2 ham; do echo "$n $f"; done; done |
  nice -n 10 xargs -P "$2" -n 2 bash -c 'timeout 1500 "$PY" "$S" ends --pairs=$0 --fam=$1 --bg="$BG" --out="$D/ends_$0_$1.csv" > "$D/ends_$0_$1.log" 2>&1; echo $0 $1 exit $?'
date -u '+%Y-%m-%d %H:%M'
