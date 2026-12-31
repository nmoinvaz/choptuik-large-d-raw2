#!/bin/bash
# the low command as documented, and its control: run_low.sh OUTDIR
. D:/choptuik-ringswing-out/tools/env.sh
D=$1
mkdir -p "$D"
cd D:/choptuik-ringswing || exit 1
B=$OUT/bg/lowall
Q=solver/newmath/ring_resonance_low_search.csv
nice -n 10 "$PY" "$S" low --bg=$B --search=$Q --out="$D/ring_resonance_low.csv" --ends_out="$D/ring_resonance_low_ends.csv" > "$D/low.log" 2>&1 &
a=$!
nice -n 10 "$PY" "$S" low --bg=$B --search=$Q --mutate=whole > "$D/low_whole.log" 2>&1
echo "mutate exit $?"
wait $a
echo "low exit $?"
grep -h "^PASS\|^FAIL\| end: D" "$D/low.log"
grep -h "^FAIL" "$D/low_whole.log" | head -20
date -u '+%Y-%m-%d %H:%M'
