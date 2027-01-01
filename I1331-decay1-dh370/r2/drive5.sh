#!/bin/bash
# grids d and g for the states of the list (D >= 8), once the walk has solved each
cd /home/nathan/Source/out-decay1
for D in "$@"; do
  f=walk/s1_${D}_G1.txt
  until grep -q "^SOLVED" walk/s1_${D}_G1.log 2>/dev/null; do sleep 20; done
  r2/run_rates.sh $f d r2/s1_${D}_G1_d
  r2/run_rates.sh $f 24,22,26,22,1e-12 r2/s1_${D}_G1_g
  echo "$(date -u '+%F %H:%M') rates d,g done D $D" >> r2/drive5.out
done
