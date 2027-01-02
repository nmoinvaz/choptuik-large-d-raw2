#!/bin/bash
# solutions 137 and 150 at D = infinity, each from the five solved states below it, as 110 and 125 were, each with a step in M, a step in J, a row, publishing and messages.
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
    cp "$OUT"/{chain.log,forecast.md,chain.sh,NEXT.md,startcheck.py,weights.py,weights.txt} $F/
    [ -s "$OUT/run/time.txt" ] && cp "$OUT/run/time.txt" $F/
    [ -f "$OUT/test125/x125.txt.log" ] && cp "$OUT/test125/x125.txt.log" $F/test125_x125.txt.log
    cp "$OUT/failed150/x150.txt.log" $F/failed150_x150.txt.log
    cp "$OUT/failed150/chain_direct.sh" $F/
    for f in "$OUT"/up/*137*.txt.log "$OUT"/up/*150*.txt.log; do [ -f "$f" ] && cp "$f" $F/; done
    for f in "$OUT"/up/n1{37,50}_M*.txt "$OUT"/up/n1{37,50}_Jup.txt; do
      [ -f "$f" ] && gzip -9 -n -c "$f" > $F/"$(basename "$f")".gz
    done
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

# solve N NEAR
solve() {
  local n=$1 near=$2 J
  s() { echo "## solution $n step $1 words $LADDER_WORDS threads 8"; now; }
  if [ ! -f up/n${n}_M105.txt ]; then
    s leap
    if ! $P leap up $n 105 --near=$near --more=80 $X; then
      grep -q 'too large for' up/x$n.txt.log && [ "$LADDER_WORDS" = 8,4 ] || fail "the solve of $n from $near at M 105"
      export LADDER_WORDS=8,5
      s leap
      $P leap up $n 105 --near=$near --more=80 $X || fail "the solve of $n from $near at M 105 in 8,5 words"
    fi
  fi
  J=$(head -1 up/n${n}_M105.txt | cut -d' ' -f2)
  say "top150: omega($n) first: $(head1 up/n${n}_M105.txt 2) (M 105, J $J, from $near), $(now) UTC. Checks in M and J follow."
  publish "the solve of $n at M 105"
  if [ ! -f up/n${n}_M113.txt ]; then
    s M
    $P ladder up $n 113 "$J" $X || fail "the step of $n to M 113"
  fi
  say "top150: $n at M 113 omega $(head1 up/n${n}_M113.txt 2), at M 105 $(head1 up/n${n}_M105.txt 2), $(now) UTC"
  publish "the step of $n to M 113"
  if [ ! -f up/n${n}_Jup.txt ]; then
    s Jup
    $P again up $n 105 $((J + 20)) Jup $X || fail "the step of $n to J $((J + 20))"
  fi
  $P high up chain.log
  local rc=$?
  echo "## solution $n done $(now), high exit $rc"
  publish "the checks of $n in M and J"
  say "top150: $n done $(now) UTC, tests exit $rc. M 113 omega $(head1 up/n${n}_M113.txt 2), M 105 J $J $(head1 up/n${n}_M105.txt 2), M 105 J $((J + 20)) $(head1 up/n${n}_Jup.txt 2). Row (solution,M,J,a,words,omega,Delta,A,step_M,step_J,number,seconds,threads): $(grep "^$n," src/solver/inner_conv/data/ladder_inf_high.csv)"
}

# log10 of the largest fields of any step in these logs
fields() { awk '/^it /{for (i = 1; i < NF; i++) if ($i == "fields" && $(i+1) == "to") { v = log($(i+2)) / log(10); if (v > m) m = v }} END { printf "%.1f", m }' "$@"; }

# 4 integer words hold fields to 1e73.4; 150 takes 5 when 137's or 125's largest, plus the 6.8 decades from 110 to 125,
# reach 1e65
words150() {
  local a=56.2 b t
  b=$(fields up/*137*.txt.log)
  t=$(awk -v a=$a -v b="$b" 'BEGIN { printf "%.1f", (b > a ? b : a) + 6.8 }')
  if awk -v t="$t" 'BEGIN { exit !(t >= 65) }'; then export LADDER_WORDS=8,5; fi
  local m="largest fields, log10: 110 49.4, 125 56.2, 137 $b; taken for 150 $t; words for 150: $LADDER_WORDS"
  echo "## $m"
  say "top150: $m"
}

solve 137 80,90,100,110,125
words150
solve 150 90,100,110,125,137
echo "## chain done"
