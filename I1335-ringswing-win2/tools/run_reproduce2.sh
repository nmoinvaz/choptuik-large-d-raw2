#!/bin/bash
# the commands whose code changed when the controls were added, as documented, with a byte comparison: run_reproduce2.sh OUTDIR
. D:/choptuik-ringswing-out/tools/env.sh
export PY S
export D=$1
mkdir -p "$D"
cd D:/choptuik-ringswing || exit 1
B=$OUT/bg/r2
B4=$OUT/bg/s4
T=solver/newmath
run() {
  local name=$1; shift
  nice -n 10 "$PY" "$S" "$@" --out="$D/ring_resonance_$name.csv" > "$D/$name.log" 2>&1
  echo "$name exit $? $(cmp -s "$D/ring_resonance_$name.csv" "$T/ring_resonance_$name.csv" && echo same || echo DIFFERS) $(date -u '+%H:%M')"
}
(run count count --bg=$B; run means means --bg=$B; run second second --bg=$B) &
(run blind blind --k=4 --bg=$B4
 nice -n 10 "$PY" "$S" planted > "$D/planted.log" 2>&1; echo "planted exit $? $(date -u '+%H:%M')") &
(run ends ends --bg=$B) &
wait
date -u '+%Y-%m-%d %H:%M'
