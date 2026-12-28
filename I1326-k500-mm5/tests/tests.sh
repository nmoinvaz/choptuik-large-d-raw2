#!/bin/bash
# finite D (the s3 state at D 16) and the LADDER_FAULT switches with the wider words
W=/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-k500
R=/Users/nathan/Source/out-k500/run
export PATH=$HOME/.cargo/bin:$PATH CARGO_BUILD_JOBS=3 CARGO_PROFILE_RELEASE_STRIP=false
cd $R || exit 1
ulimit -t $((4 * 3600))
P="nice -n 10 /Users/nathan/Source/venv-1326k/bin/python -u $W/solver/inner_conv"
run() { echo "== $1 $(date -u +%T)"; shift; "$@"; echo "== exit $?"; }
for m in "" product elimination; do
  run "dd check, fixed 8,4 ${m:-plain}" env LADDER_WORDS=8,4 $P/check_ladder_dd.py s3_16.txt 16 --num=fixed ${m:+--mutate=$m}
done
run "dd check, fixed 12,3 plain" env LADDER_WORDS=12,3 $P/check_ladder_dd.py s3_16.txt 16 --num=fixed
for m in "" accept product; do
  run "f64 check (dd) ${m:-plain}" $P/check_ladder_f64.py s3_16.txt 16 ${m:+--mutate=$m}
done
B=/Users/nathan/Source/out-k500/bin/ladder_wide
for w in 6,4 8,4 12,3; do
  in=fin_6,4.txt; [ $w = 6,4 ] && in=s3_16.txt
  run "D 16 at $w from $in" env LADDER_WORDS=$w nice -n 10 $B $in fin_$w.txt 14 0 2 8 1e-20
done
echo "== all done"
