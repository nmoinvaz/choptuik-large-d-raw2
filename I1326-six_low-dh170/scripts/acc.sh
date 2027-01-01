#!/bin/bash
# usage: acc.sh ACCDIR ; the SOLVED solves of solution 6 as flow_period.py table reads them: ACCDIR/logs/s6_<D>_<start>.log, ACCDIR/sol/<file>
# G1 walk: r8, r11, r14; moved starts (G1_hup, G1_hdn): r9; second grid (G2): r12, r15, r17; D 3.936: r16
O=/home/nathan/Source/out-six_low
a=$O/$1; mkdir -p $a/logs $a/sol
for f in $O/r8/s6_*_G1.log $O/r11/s6_3.935_G1.log $O/r11/s6_3.9375_G1.log $O/r14/s6_3.9365_G1.log $O/r9/s6_*_G1_hup.log $O/r9/s6_*_G1_hdn.log $O/r12/s6_*_G2.log $O/r15/s6_*_G2.log $O/r16/s6_*_G1.log $O/r17/s6_*_G2.log; do
  [ -f $f ] || continue
  grep -q '^SOLVED' $f || { echo "skip $f (no SOLVED)"; continue; }
  cp -n $f $a/logs/; s=${f%.log}.txt; cp -n $s $a/sol/
done
ls $a/logs | wc -l
