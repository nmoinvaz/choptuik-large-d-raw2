#!/bin/bash
# the blind search: every closed ray of solution 4's states below D 5: run_s4rings.sh OUTDIR NPROC D...
. D:/choptuik-ringswing-out/tools/env.sh
export PY BG OUT
export D=$1
R=D:/choptuik-ringswing/solver/newmath/light_rays_higher.py
export R
P=$2
shift 2
mkdir -p "$D"
cd "$OUT" || exit 1
printf '%s\n' "$@" | nice -n 10 xargs -P "$P" -I{} bash -c 'timeout 3000 "$PY" "$R" rings "$OUT/bg/s4/s4_{}_nq128.npz" --solution=4 --out="$D/rings_{}.csv" > "$D/rings_{}.log" 2>&1; echo {} exit $?'
date -u '+%Y-%m-%d %H:%M'
