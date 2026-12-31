#!/bin/sh
# usage: solve_s2.sh D...   solution 2 at D: predict from the four nearest states, then Newton (rtshoot, solver/rt/shoot, profile quick)
export RAYON_NUM_THREADS=1
O=C:/Users/nathan/Source/out-waves3; I=$O/in/s2rt; X=$O/bin/rtshoot.exe
cd $O/s2new
for D in "$@"; do
  near=$(ls $I/*.rts | grep -v 'D3.431250000000008.rts' | awk -v D=$D '{n=$0; sub(/.*\/s?2?_?D/,"",n); sub(/(_solved)?\.rts$/,"",n); d=n-D; if (d<0) d=-d; print d, $0}' | sort -g | head -4 | awk '{print $2}')
  echo "from $near"
  $X predict start_$D.rts $near --to=$D > predict_$D.log 2>&1 || { echo "predict $D failed"; continue; }
  nice -n 10 $X newton start_$D.rts s2_D${D}_solved.rts > newton_$D.log 2>&1
  echo "D $D exit $?: $(grep -E '^(SOLVED|NOT SOLVED)' newton_$D.log | tail -1 | cut -c1-160)"
done
date -u '+%H:%M:%S'
