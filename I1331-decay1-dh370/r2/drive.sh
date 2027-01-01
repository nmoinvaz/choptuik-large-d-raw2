#!/bin/bash
# for each D in the list: wait for the walk's state, then run grids a and b (two processes)
cd /home/nathan/Source/out-decay1
for D in "$@"; do
  f=walk/s1_${D}_G1.txt
  until grep -q "^SOLVED" walk/s1_${D}_G1.log 2>/dev/null; do sleep 20; done
  for g in a b; do r2/run_rates.sh $f $g r2/s1_${D}_G1_$g & done
  wait
  echo "$(date -u '+%F %H:%M') rates done D $D"
done
