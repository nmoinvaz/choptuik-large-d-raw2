#!/bin/bash
# one Newton step of solution 100 (M 73, J 874, 6,4 words) at 4, 8 and 12 threads; the solver exits 1 after one step
cd /Users/nathan/Source/out-k500/run || exit 1
for t in 4 8 12; do
  echo "## threads $t load $(uptime | awk -F'load averages: ' '{print $2}') at $(date -u '+%H:%M:%S')"
  LADDER_WORDS=6,4 nice -n 10 ../bin/ladder_k500 ../up/n100_M73.txt timing.out 0 0 $t 1 1e-20
done
