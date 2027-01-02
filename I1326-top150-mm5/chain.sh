#!/bin/bash
# solutions 137 and 150 at D = infinity, each from five solved states.  137 goes straight from 80..125; if that solve
# fails, over 130, and then 137 and 150 take the states 90..130 and 100..137.
# Run: nohup ./chain.sh >> chain.log 2>&1 < /dev/null &     A stage whose state exists is skipped; a stopped solve goes
# on from its last Newton step (up/*.part.it).
OUT=/Users/nathan/Source/out-top150
T5=nathans-macbook-air-m5-3/t5
F=I1326-top150-mm5
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export LADDER_NUM=fixed LADDER_ITERATE=1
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
    cp "$OUT/failed150/chain_direct.sh" "$OUT/planted.py" "$OUT/loo.py" "$OUT/spread.py" $F/
    cp "$OUT/run/x137_first_runs.log" $F/x137_first_runs.log
    for f in "$OUT"/failed137/*.log; do [ -f "$f" ] && cp "$f" $F/failed137_"$(basename "$f")"; done
    for f in "$OUT"/up/*130*.txt.log "$OUT"/up/*137*.txt.log "$OUT"/up/*150*.txt.log; do [ -f "$f" ] && cp "$f" $F/; done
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

# leap N NEAR WORDS: the solve of N at M 105, J = order + 80
leap() {
  local n=$1 near=$2
  [ -f up/n${n}_M105.txt ] && return 0
  export LADDER_WORDS=$3
  s leap
  $P leap up $n 105 --near=$near --more=80 $X || return 1
  say "top150: omega($n) first: $(head1 up/n${n}_M105.txt 2) (M 105, J $(head -1 up/n${n}_M105.txt | cut -d' ' -f2), from $near), $(now) UTC"
  publish "the solve of $n at M 105"
}
s() { echo "## solution $n step $1 words $LADDER_WORDS threads 8"; now; }

# checks N: a step in M, a step in J, a row
checks() {
  local n=$1 J
  J=$(head -1 up/n${n}_M105.txt | cut -d' ' -f2)
  export LADDER_WORDS=8,5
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

near137=80,90,100,110,125
near150=90,100,110,125,137
n=137
if [ ! -d failed137/over130 ] && ! leap 137 $near137 8,7; then
  mkdir -p failed137/over130
  mv up/x137.txt* up/start137.txt failed137/
  publish "137 straight from 80..125 failed, going over 130"
  say "top150: 137 straight from $near137 failed in 8,7 words at $(now) UTC; going over 130 by itself. See $OUT/failed137"
fi
if [ -d failed137/over130 ]; then
  near137=90,100,110,125,130
  near150=100,110,125,130,137
  n=130
  leap 130 80,90,100,110,125 8,7 || fail "the solve of 130 from 80,90,100,110,125"
  n=137
  leap 137 $near137 8,7 || fail "the solve of 137 from $near137"
fi
checks 137
n=150
# 150 needs 1251/1155 of 137's memory; at most 14 GB
peak=$(cat up/x137.txt.log run/x137_first_runs.log chain.log 2>/dev/null | awk 'match($0, /peak [0-9.]+ GB/) { v = substr($0, RSTART + 5, RLENGTH - 8) + 0; if (v > m) m = v } END { printf "%.2f", m }')
W=8,7
awk -v p="$peak" 'BEGIN { exit !(p * 1.084 > 13.8) }' && W=8,6
leap 150 $near150 $W || fail "the solve of 150 from $near150 in $W words"
checks 150
echo "## chain done"
