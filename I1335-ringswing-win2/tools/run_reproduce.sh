#!/bin/bash
# each documented command as written (single process each), then a byte comparison with the tracked table: run_reproduce.sh OUTDIR
. D:/choptuik-ringswing-out/tools/env.sh
export PY S
export D=$1
mkdir -p "$D"
cd D:/choptuik-ringswing || exit 1
B=$OUT/bg/r2
T=solver/newmath
run() { local name=$1; shift; nice -n 10 "$PY" "$S" "$@" --out="$D/ring_resonance_$name.csv" > "$D/$name.log" 2>&1
        echo "$name exit $? $(cmp -s "$D/ring_resonance_$name.csv" "$T/ring_resonance_$name.csv" && echo same || echo DIFFERS) $(date -u '+%H:%M')"; }
(run loo loo --bg=$B; run drive drive --bg=$B; run means means --bg=$B; run periods periods --bg=$B; run curve curve --bg=$B
 run average average --bg=$B --order=3; run second second --bg=$B
 run predict predict --k=4 --D=3.9,3.8,4.1,4.3,4.5 --bg=$OUT/bg/s4; run blind blind --k=4 --bg=$OUT/bg/s4) &
(run ends ends --bg=$B; run turning resonant --bg=$B --ends=$T/ring_resonance_ends.csv) &
(run count count --bg=$B
 nice -n 10 "$PY" "$S" count --bg=$B --mutate=period > "$D/count_period.log" 2>&1; echo "count --mutate=period exit $? $(date -u '+%H:%M')"
 nice -n 10 "$PY" "$S" ends --bg=$B --mutate=s0 > "$D/ends_s0.log" 2>&1; echo "ends --mutate=s0 exit $? $(date -u '+%H:%M')") &
wait
date -u '+%Y-%m-%d %H:%M'
