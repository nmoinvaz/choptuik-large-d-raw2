#!/bin/sh
# usage: solve_s2.sh D...   (solution 2: predict from the four nearest states, then Newton; rtshoot built from solver/rt/shoot, profile quick)
export RAYON_NUM_THREADS=1
O=~/Source/out-waves2; I=$O/in; X=$O/rtshoot-target/quick/rtshoot.exe
mkdir -p $O/s2new && cd $O/s2new
for D in "$@"; do
  near=$(ls $I/s2rt/D*.rts $I/s2new/D*.rts | grep -v D3.431250000000008 | awk -v D=$D '{n=$0; sub(/.*\/D/,"",n); sub(/\.rts$/,"",n); d=n-D; if (d<0) d=-d; print d, $0}' | sort -g | head -4 | awk '{print $2}')
  $X predict start_$D.rts $near --to=$D > predict_$D.log 2>&1 || { echo "predict $D failed"; continue; }
  nice -n 10 $X newton start_$D.rts s2_D${D}_solved.rts > newton_$D.log 2>&1
  echo "D $D exit $? from $(echo $near | sed 's#[^ ]*/D##g'): $(grep -E '^(SOLVED|NOT SOLVED)' newton_$D.log | tail -1 | cut -c1-150)"
done
date -u '+%H:%M:%S'
