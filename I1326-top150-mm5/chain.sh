#!/bin/bash
# solution 150 at D = infinity: the leap from 100, 110, 125, a step in M, a step in J, a row, publishing and messages.
# Run: nohup ./chain.sh >> chain.log 2>&1 < /dev/null &     A stage whose state exists is skipped; a stopped solve goes
# on from its last Newton step (up/*.part.it).
OUT=/Users/nathan/Source/out-top150
T5=nathans-macbook-air-m5-3/t5
F=I1326-top150-mm5
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export LADDER_NUM=fixed LADDER_WORDS=8,4 LADDER_ITERATE=1
ulimit -t 1382400
cd "$OUT" || exit 1
P="/Users/nathan/Source/venv-1326k/bin/python -u $OUT/src/solver/inner_conv/ladder_climb.py"
X="--threads=8 --tol=1e-20 --exe=$OUT/bin/ladder_timed"
now() { date -u '+%Y-%m-%d %H:%M:%S'; }
head1() { sed -n "$2p" "$1" | cut -c1-20; }
say() { hc send $T5 "$1" || echo "## hc send failed $(now): $1"; }
publish() {
  (
    cd raw2 || exit 1
    cp "$OUT"/{chain.log,forecast.md,chain.sh,NEXT.md,startcheck.py} $F/
    [ -s "$OUT/run/time.txt" ] && cp "$OUT/run/time.txt" $F/
    for f in "$OUT"/up/*150*.txt.log; do [ -f "$f" ] && cp "$f" $F/; done
    for f in "$OUT"/up/n150_M*.txt "$OUT"/up/n150_Jup.txt; do [ -f "$f" ] && gzip -9 -n -c "$f" > $F/"$(basename "$f")".gz; done
    python3 make_index.py && git add $F INDEX.md && git commit -qm "$F: $1" || exit 1
    git pull -q --rebase || { python3 make_index.py && git add INDEX.md && GIT_EDITOR=true git rebase --continue; } || exit 1
    git push -q
  ) || say "top150: publishing to raw2 failed at $(now) UTC, the files are in $OUT"
}
fail() {
  echo "## chain stopped: $1 $(now)"
  publish "stopped: $1"
  say "top150 stopped at $(now) UTC: $1. See $OUT/chain.log and NEXT.md"
  exit 1
}
s() { echo "## solution 150 step $1 words $LADDER_WORDS threads 8"; now; }

if [ ! -f up/n150_M105.txt ]; then
  s leap
  $P leap up 150 105 --near=100,110,125 $X || fail "the solve from 100, 110, 125 at M 105"
fi
J=$(head -1 up/n150_M105.txt | cut -d' ' -f2)
say "top150 omega first: $(head1 up/n150_M105.txt 2) (M 105, J $J), done $(now) UTC. Checks in M and J follow."
publish "the solve of 150 at M 105"
if [ ! -f up/n150_M113.txt ]; then
  s M
  $P ladder up 150 113 "$J" $X || fail "the step to M 113"
fi
say "top150: M 113 omega $(head1 up/n150_M113.txt 2), M 105 $(head1 up/n150_M105.txt 2), $(now) UTC"
publish "the step to M 113"
if [ ! -f up/n150_Jup.txt ]; then
  s Jup
  $P again up 150 105 $((J + 40)) Jup $X || fail "the step to J $((J + 40))"
fi
$P high up chain.log
rc=$?
echo "## solution 150 done $(now), high exit $rc"
publish "the checks in M and J"
say "top150 done $(now) UTC, tests exit $rc. M 113 omega $(head1 up/n150_M113.txt 2), M 105 J $J $(head1 up/n150_M105.txt 2), M 105 J $((J + 40)) $(head1 up/n150_Jup.txt 2). Row (solution,M,J,a,words,omega,Delta,A,step_M,step_J,number,seconds,threads): $(grep '^150,' src/solver/inner_conv/data/ladder_inf_high.csv)"
echo "## chain done"
