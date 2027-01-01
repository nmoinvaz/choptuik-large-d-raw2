#!/bin/bash
# finer quadrature grids (pieces, points, outer, coeffs, rtol) on the states of the list
cd /home/nathan/Source/out-decay1
for D in "$@"; do
  f=walk/s1_${D}_G1.txt
  until grep -q "^SOLVED" walk/s1_${D}_G1.log 2>/dev/null; do sleep 20; done
  for g in "32,24,28,22,1e-12:h" "28,26,28,24,1e-12:i" "40,22,26,22,1e-12:j"; do
    r2/run_rates.sh $f "${g%:*}" r2/s1_${D}_G1_${g#*:}
  done
  echo "$(date -u '+%F %H:%M') rates h,i,j done D $D" >> r2/drive6.out
done
