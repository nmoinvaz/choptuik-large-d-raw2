#!/bin/bash
# solution 150: a leap from 75 to 125 at M 105, one step to M 113, no step in J; the row and a message to t5.
# Each solve starts only with its peak plus 5 GB available, else after the other session's end_dd19.
OUT=/Users/nathan/Source/out-k500
REPO=/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-k500
T5=nathans-macbook-air-m5-3/t5
cd "$OUT" || exit 1
P="/Users/nathan/Source/venv-1326k/bin/python -u $REPO/solver/inner_conv/ladder_climb.py"
export LADDER_NUM=fixed LADDER_WORDS=8,5
ulimit -t 691200
now() { date -u '+%Y-%m-%d %H:%M:%S'; }
avail() { vm_stat | awk '/page size/ {p=$8} /Pages (free|inactive|speculative|purgeable)/ {s+=$NF} END {printf "%d", s*p/1e9}'; }
room() {
  a=$(avail); echo "## $a GB available, $1 wanted $(now)"
  [ "$a" -ge "$1" ] && return
  wait-arriba file --timeout 24h /Users/nathan/Source/out-dd7/end_dd19
}
solves() {
  awk '/^## solution/ {s = ($3 == 150) ? $5 : ""} s != "" && /steps, .* exit 0/ {sub(/^ +/, ""); printf "%s: %s; ", s, $0}' chain.log
}
trap 'rc=$?; echo "## chain exit $rc $(now)"; [ $rc = 0 ] || hc send $T5 "k500 mm5 chain_150 stopped, exit $rc, see ~/Source/out-k500/chain.log"' EXIT
T=8
X="--threads=$T --tol=1e-20 --exe=$OUT/bin2/ladder"
s() { echo "## solution 150 step $1 words $LADDER_WORDS threads $T"; now; }
room 17 || exit 1
s leap; $P leap up 150 105 --near=75,90,100,110,125 --more=125 $X || exit 1
J=$(head -1 up/n150.txt | cut -d' ' -f2)
room 19 || exit 1
s M; $P ladder up 150 113 "$J" $X || exit 1
echo "## solution 150 has no step in J"
$P high up "$OUT"/chain*.log || { echo "## solution 150 fails its tests"; exit 1; }
echo "## solution 150 done $(now)"
hc send $T5 "k500 mm5 150 done at $(now) UTC, $T threads, words $LADDER_WORDS. $(solves)row (solution,M,J,a,words,omega,Delta,A,step_M,step_J,number,seconds,threads): $(grep '^150,' "$REPO/solver/inner_conv/data/ladder_inf_high.csv")"
