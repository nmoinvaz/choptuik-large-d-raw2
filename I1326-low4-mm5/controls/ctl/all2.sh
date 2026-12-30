#!/bin/sh
cd /Users/nathan/Source/out-low4
for r in "s105 --scale=1.05" "s6 --scale=1.000001" "s6_ref --scale=1.000001 --mutate=ref"; do
  ./ctl/ctl2.sh $r
done
