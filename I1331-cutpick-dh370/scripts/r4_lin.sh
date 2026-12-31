#!/bin/bash
# r4_lin.sh ROUND: the ends of rounds 8, 12 and 16 of family b's bisection, stopped at step 30000 (past crossing 5)
cd /home/nathan/Source/out-cutpick || exit 1
R=$1
while read k lo hi w; do
  for e in lo hi; do
    p=${!e}
    scripts/r4_trace.sh $R b ${e}$k $p --maxn=30000 &
  done
  wait
done < $R/pairs.txt
