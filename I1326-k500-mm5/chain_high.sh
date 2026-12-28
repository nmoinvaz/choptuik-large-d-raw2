#!/bin/bash
# chain_high.sh N:NEAR ...: each solution in turn: a leap from the states NEAR, one step in M, one step in J, a row in
# the CSV, and a message to t5.  Stops at the first refused solve.  Words F,I per solution are in words.txt ("N F,I").
OUT=/Users/nathan/Source/out-k500
REPO=/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-k500
T5=nathans-macbook-air-m5-3/t5
cd "$OUT" || exit 1
P="/Users/nathan/Source/venv-1326k/bin/python -u $REPO/solver/inner_conv/ladder_climb.py"
export LADDER_NUM=fixed
now() { date -u '+%Y-%m-%d %H:%M:%S'; }
load() { uptime | awk -F"load averages: " '{split($2, l, " "); print int(l[1])}'; }
solves() {
  awk -v n="$1" '/^## solution/ {s = ($3 == n) ? $5 : ""} s != "" && /steps, .* exit 0/ {sub(/^ +/, ""); printf "%s: %s; ", s, $0}' chain.log
}
trap 'rc=$?; echo "## chain exit $rc $(now)"; [ $rc = 0 ] || hc send $T5 "k500 mm5 chain stopped, exit $rc, see ~/Source/out-k500/chain.log"' EXIT
for a in "$@"; do
  n=${a%%:*}
  near=${a#*:}
  w=$(awk -v n="$n" '$1 == n {print $2}' words.txt)
  [ -n "$w" ] || { echo "no words for $n in words.txt"; exit 1; }
  export LADDER_WORDS=$w
  T=4
  [ "$(load)" -lt 10 ] && T=8
  X="--threads=$T --tol=1e-20 --exe=$OUT/bin/ladder_k500"
  # harmonics: 8.5 sqrt(n) rounded up to 8m+1
  M=$(python3 -c "import math; print(8 * math.ceil((8.5 * math.sqrt($n) - 1) / 8) + 1)")
  s() { echo "## solution $n step $1 words $LADDER_WORDS threads $T"; now; }
  s leap; $P leap up "$n" "$M" --near="$near" --more=$((n - 25)) $X || exit 1
  J=$(head -1 "up/n$n.txt" | cut -d' ' -f2)
  s M; $P ladder up "$n" $((M + 8)) "$J" $X || exit 1
  s Jup; $P again up "$n" "$M" $((J + 20)) Jup $X || exit 1
  $P high up "$OUT"/chain*.log || { echo "## solution $n fails its tests"; exit 1; }
  echo "## solution $n done $(now)"
  hc send $T5 "k500 mm5 $n done at $(now) UTC, $T threads. $(solves "$n")row (solution,M,J,a,words,omega,Delta,A,step_M,step_J,number,seconds,threads): $(grep "^$n," "$REPO/solver/inner_conv/data/ladder_inf_high.csv")"
  [ ! -s run/timing.log ] && [ "$(load)" -lt 8 ] && ./timing.sh > run/timing.log 2>&1
done
echo "## chain done"
