#!/bin/bash
# grids c and e, one process at a time, for each D once grids a and b are done
cd /home/nathan/Source/out-decay1
for D in "$@"; do
  f=walk/s1_${D}_G1.txt
  until grep -q "rates done D $D\$" r2/drive.out 2>/dev/null; do sleep 20; done
  for g in c e; do r2/run_rates.sh $f $g r2/s1_${D}_G1_$g; done
  echo "$(date -u '+%F %H:%M') rates c,e done D $D"
done
