#!/bin/bash
# every check and its negative control, against the code as it stands: run_controls.sh OUTDIR
. D:/choptuik-ringswing-out/tools/env.sh
export PY S
export D=$1
mkdir -p "$D"
cd D:/choptuik-ringswing || exit 1
run() { local name=$1; shift; timeout 2400 nice -n 10 "$PY" "$S" "$@" > "$D/$name.log" 2>&1; echo "$name exit $? : $(grep -m1 '^FAIL ' "$D/$name.log" | cut -c1-200)"; }
B=$OUT/bg/r2
(run planted planted
 run planted_period planted --mutate=period
 run planted_bracket planted --mutate=bracket
 run planted_harmonic planted --mutate=harmonic
 run derive derive
 run derive_generator derive --mutate=generator
 run derive_bracket derive --mutate=bracket
 run derive_fold derive --mutate=fold
 run loo loo --bg=$B
 run loo_period loo --bg=$B --mutate=period) &
(run average_harmonic average --bg=$B --order=3 --mutate=harmonic
 run average_bracket average --bg=$B --order=3 --mutate=bracket) &
wait
date -u '+%Y-%m-%d %H:%M'
