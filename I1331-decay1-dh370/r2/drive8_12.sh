#!/bin/bash
cd /home/nathan/Source/out-decay1
for D in 12 9; do
  for g in "96,22,26,22,1e-12:o" "128,22,26,22,1e-12:p"; do
    r2/run_rates.sh walk/s1_${D}_G1.txt "${g%:*}" r2/s1_${D}_G1_${g#*:}
    echo "$(date -u '+%F %H:%M') rates ${g#*:} done D $D" >> r2/drive8.out
  done
done
