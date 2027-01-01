#!/bin/bash
# grids a, b, c, e one after another for each D of the list, once the walk has solved it
cd /home/nathan/Source/out-decay1
for D in "$@"; do
  f=walk/s1_${D}_G1.txt
  until grep -q "^SOLVED" walk/s1_${D}_G1.log 2>/dev/null; do sleep 20; done
  for g in a b c e; do r2/run_rates.sh $f $g r2/s1_${D}_G1_$g; done
  echo "$(date -u '+%F %H:%M') rates a,b,c,e done D $D"
done
