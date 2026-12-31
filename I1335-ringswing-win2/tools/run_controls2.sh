#!/bin/bash
# the negative controls added for checks that had none: run_controls2.sh OUTDIR
. D:/choptuik-ringswing-out/tools/env.sh
export PY S
export D=$1
mkdir -p "$D"
cd D:/choptuik-ringswing || exit 1
B=$OUT/bg/r2
B4=$OUT/bg/s4
run() { local name=$1; shift; timeout 2400 nice -n 10 "$PY" "$S" "$@" > "$D/$name.log" 2>&1; echo "$name exit $? : $(grep -m1 '^FAIL \|Error' "$D/$name.log" | cut -c1-170)"; }
(run sample_missing sample "$OUT/in/none.rts" --bg="$D/none"
 run planted_kappa planted --mutate=kappa
 run means_swap means --bg=$B --mutate=swap
 run second_family second --bg=$B --pairs=2second --mutate=family) &
(run blind_guess blind --k=4 --bg=$B4 --mutate=guess
 run blind_rings blind --k=4 --bg=$B4 --mutate=rings
 run count_end count --bg=$B --pairs=1last --mutate=end) &
(run ends_harmonic ends --bg=$B --pairs=2second --fam=ham --mutate=harmonic
 run ends_join ends --bg=$B --pairs=2second --fam=ham --mutate=join) &
wait
date -u '+%Y-%m-%d %H:%M'
