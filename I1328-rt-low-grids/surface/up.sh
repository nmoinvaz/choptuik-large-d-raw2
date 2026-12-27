#!/bin/bash
# up.sh LIST FOLDER THREADS: each point of LIST (D, size, next size) solved again at the next size from its stored state
set -uo pipefail
O=/c/Users/nathan/Source/out-rterr; cd $O || exit 9; X=./target/quick/rtshoot.exe; export RAYON_NUM_THREADS=$3; mkdir -p up logs
while read -r d m n; do
  k=D${d}_M$n; [ -e logs/$k.done ] && continue
  { date -u; $X regrid $2/D${d}_M$m.rts up/${k}_start.rts --M=$n --kc=160
    if [ $n = 256 ]; then a="--near=5e4 --fix=mu --slope=1"; elif [ $n = 192 ]; then a="--near=200"; else a=""; fi
    timeout 5400 $X newton up/${k}_start.rts up/$k.rts --jac=f64 --kc=160 --steps=1 $a; echo "$k rc $?"; date -u; } > logs/$k.log 2>&1
  echo "$k $(grep -h 'SOLVED' logs/$k.log | tail -1 | cut -c1-200)" >> $1.out; : > logs/$k.done
done < $2/$1.txt
echo "end $(date -u +%T)" >> $1.out
