#!/bin/bash
# s2.sh LIST: each D of LIST from its nearest solved states at 96 points, then again at 128
set -uo pipefail
cd ~/Source/out-rterr || exit 9; Y=~/Source/out-rtwalk192/rtshoot18; X=~/Source/out-rtq/target/quick/rtshoot; export RAYON_NUM_THREADS=6; mkdir -p t logs; L=$1
while read -r d near; do
  k=D$d; [ -e logs/$k.done6 ] && continue; s=""; for f in $near; do [ -s $f ] && s="$s $f"; done
  { date -u; echo "from$s"; $X predict t/${k}_start.rts $s --to=$d && timeout 900 nice -n 10 $X newton t/${k}_start.rts t/${k}_M96.rts --jac=f64 --kc=160 --steps=1; echo "$k M 96 rc $?"; } > logs/${k}_M96.log 2>&1
  { date -u; $X regrid t/${k}_M96.rts t/${k}_M128start.rts --M=128 --kc=160 && timeout 1800 nice -n 10 $Y newton t/${k}_M128start.rts t/${k}_M128.rts --jac=f64 --kc=160 --steps=1; echo "$k M 128 rc $?"; } > logs/${k}_M128.log 2>&1
  for M in 96 128; do echo "${k}_M$M $(grep -h SOLVED logs/${k}_M$M.log | tail -1 | cut -c1-200)" >> $L.out; done; : > logs/$k.done6
done < $L
echo "end $(date -u +%T)" >> $L.out
