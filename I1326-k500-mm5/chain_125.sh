#!/bin/bash
# solution 125 from the solved leap (up/n125_M97.txt): one step in M, one step in J, the row and a message to t5
OUT=/Users/nathan/Source/out-k500
REPO=/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-k500
T5=nathans-macbook-air-m5-3/t5
cd "$OUT" || exit 1
P="/Users/nathan/Source/venv-1326k/bin/python -u $REPO/solver/inner_conv/ladder_climb.py"
export LADDER_NUM=fixed LADDER_WORDS=7,4
ulimit -t 345600
now() { date -u '+%Y-%m-%d %H:%M:%S'; }
load() { uptime | awk -F"load averages: " '{split($2, l, " "); print int(l[1])}'; }
trap 'rc=$?; echo "## chain exit $rc $(now)"; [ $rc = 0 ] || hc send $T5 "k500 mm5 chain_125 stopped, exit $rc, see ~/Source/out-k500/chain.log"' EXIT
T=4
[ "$(load)" -lt 10 ] && T=8
X="--threads=$T --tol=1e-20 --exe=$OUT/bin/ladder_k500"
s() { echo "## solution 125 step $1 words $LADDER_WORDS threads $T"; now; }
s M; $P ladder up 125 105 1085 $X || exit 1
s Jup; $P again up 125 97 1105 Jup $X || exit 1
$P high up "$OUT"/chain*.log || { echo "## solution 125 fails its tests"; exit 1; }
echo "## solution 125 done $(now)"
hc send $T5 "k500 mm5 125 done at $(now) UTC, $T threads, row: $(grep '^125,' "$REPO/solver/inner_conv/data/ladder_inf_high.csv")"
