#!/bin/sh
cd /Users/nathan/Source/out-low4
for r in "s8 --scale=1.00000001" "s8_ref --scale=1.00000001 --mutate=ref"; do
  ./ctl/ctl2.sh $r
done
