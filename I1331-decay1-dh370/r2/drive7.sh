#!/bin/bash
cd /home/nathan/Source/out-decay1
for D in 12 10.5; do
  f=walk/s1_${D}_G1.txt
  for g in "48,22,26,22,1e-12:k" "32,30,28,22,1e-12:l" "32,32,28,30,1e-12:m" "64,22,26,22,1e-12:n"; do
    r2/run_rates.sh $f "${g%:*}" r2/s1_${D}_G1_${g#*:}
  done
  echo "$(date -u '+%F %H:%M') rates k,l,m,n done D $D" >> r2/drive7.out
done
