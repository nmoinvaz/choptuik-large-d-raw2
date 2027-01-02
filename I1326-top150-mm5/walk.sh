#!/bin/bash
# Solutions 130, 137, 150 at D = infinity, each from the five solved states below it.  A solve that fails is tried with
# J = order + 80, then with J = order + n - 25 (what 110 and 125 converged with); if both fail, the step in n is halved.
# Start, and restart after any stop:
#   cd /Users/nathan/Source/out-top150 && nohup ./walk.sh >> chain.log 2>&1 < /dev/null &
# No nice here: ladder_climb.py starts the solver at nice +10.  In zsh run "setopt nobgnice" first.
# A solved state is skipped, a stopped solve goes on from its last Newton step (up/*.part.it), a failed try is not
# repeated (failed/).
# Stops: 150 done; a step below 4 fails both ways; no new solve after DEADLINE; 24 Newton steps or an overflow end a
# solve; ulimit on each process.
OUT=/Users/nathan/Source/out-top150
T5=nathans-macbook-air-m5-3/t5
F=I1326-top150-mm5
DEADLINE=202701061200
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export LADDER_NUM=fixed LADDER_ITERATE=1 LADDER_WORDS=8,5
ulimit -t 1382400
cd "$OUT" || exit 1
P="/Users/nathan/Source/venv-1326k/bin/python -u $OUT/src/solver/inner_conv/ladder_climb.py"
X="--threads=8 --tol=1e-20 --exe=$OUT/bin/ladder_timed"
now() { date -u '+%Y-%m-%d %H:%M:%S'; }
head1() { sed -n "$2p" "$1" | cut -c1-20; }
say() { hc send $T5 "$1" < /dev/null || echo "## hc send failed $(now): $1"; }
publish() {
  (
    cd raw2 || exit 1
    cp "$OUT"/{chain.log,forecast.md,walk.sh,NEXT.md,startcheck.py,weights.py,weights.txt,planted.py,loo.py,spread.py} $F/
    [ -s "$OUT/run/time.txt" ] && cp "$OUT/run/time.txt" $F/
    for f in "$OUT"/up/*.txt.log; do [ -f "$f" ] && cp "$f" $F/; done
    for d in "$OUT"/failed/*/; do
      for f in "$d"*.log; do [ -f "$f" ] && cp "$f" $F/"failed_$(basename "$d")_$(basename "$f")"; done
    done
    for f in "$OUT"/up/n12[6-9]_*.txt "$OUT"/up/n1[3-9][0-9]_*.txt; do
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

# the five highest solved numbers below N, comma separated
below() { ls up | sed -n 's/^n\([0-9]*\)\.txt$/\1/p' | awk -v n="$1" '$1 < n' | sort -n | tail -5 | paste -sd, -; }

# try N MORE: one leap to N with J = order + MORE
try() {
  local n=$1 more=$2 near last tag
  near=$(below $n)
  last=${near##*,}
  tag=${n}_from_${last}_more${more}
  [ -d failed/$tag ] && return 1
  [ "$(date -u +%Y%m%d%H%M)" -lt $DEADLINE ] || fail "past the deadline $DEADLINE, no new solve of $n"
  echo "## solution $n step leap words $LADDER_WORDS threads 8"
  echo "from $near, J = order + $more"
  now
  if $P leap up $n 105 --near=$near --more=$more $X; then
    cp up/n$n.txt up/n${n}_M105.txt
    say "top150: omega($n) first: $(head1 up/n$n.txt 2) (M 105, J $(head -1 up/n$n.txt | cut -d' ' -f2), from $near), $(now) UTC"
    publish "the solve of $n at M 105"
    return 0
  fi
  grep -qE 'too large for|no convergence' up/x$n.txt.log || [ -f up/x$n.txt ] || fail "the solver of $n ended without a verdict"
  mkdir -p failed/$tag
  mv up/x$n.txt* up/start$n.txt failed/$tag/
  publish "the solve of $n from $last with J order+$more failed"
  say "top150: $n from $near with J order+$more failed at $(now) UTC; the next try starts by itself"
  return 1
}

# reach N: solve N, halving the step when both J rules fail
reach() {
  local n=$1 near last
  while [ ! -f up/n$n.txt ]; do
    near=$(below $n)
    last=${near##*,}
    try $n 80 && return
    try $n $((n - 25)) && return
    [ $((n - last)) -ge 4 ] || fail "$n from $last fails with both J rules"
    reach $(((last + n) / 2))
  done
}

# checks N: a step in M, a step in J, a row; a failed check is reported and the walk goes on
checks() {
  local n=$1 J rc
  [ -f up/n${n}_M105.txt ] || cp up/n$n.txt up/n${n}_M105.txt
  J=$(head -1 up/n${n}_M105.txt | cut -d' ' -f2)
  if [ ! -f up/n${n}_M113.txt ]; then
    echo "## solution $n step M words $LADDER_WORDS threads 8"; now
    $P ladder up $n 113 "$J" $X || { say "top150: the step of $n to M 113 failed"; return 1; }
    publish "the step of $n to M 113"
  fi
  say "top150: $n at M 113 omega $(head1 up/n${n}_M113.txt 2), at M 105 $(head1 up/n${n}_M105.txt 2), $(now) UTC"
  if [ ! -f up/n${n}_Jup.txt ]; then
    echo "## solution $n step Jup words $LADDER_WORDS threads 8"; now
    $P again up $n 105 $((J + 20)) Jup $X || { say "top150: the step of $n to J $((J + 20)) failed"; return 1; }
  fi
  $P high up chain.log
  rc=$?
  echo "## solution $n done $(now), high exit $rc"
  publish "the checks of $n in M and J"
  say "top150: $n done $(now) UTC, tests exit $rc. M 113 omega $(head1 up/n${n}_M113.txt 2), M 105 J $J $(head1 up/n${n}_M105.txt 2), M 105 J $((J + 20)) $(head1 up/n${n}_Jup.txt 2). Row (solution,M,J,a,words,omega,Delta,A,step_M,step_J,number,seconds,threads): $(grep "^$n," src/solver/inner_conv/data/ladder_inf_high.csv)"
}

mkdir -p failed
echo "## walk started $(now), pid $$, nice $(ps -o nice= -p $$)"
reach 130
reach 137
checks 137
reach 150
checks 150
checks 130
echo "## chain done"
