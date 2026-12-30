#!/usr/bin/bash
# second solution at D = 4, 5 and 6 from stored neighbors put on one grid: a start by extrapolation, then Newton at 64 and 96 points
O=$HOME/Source/out-wholeD; cd "$O" || exit 1; export RAYON_NUM_THREADS=2; mkdir -p at/g; N=0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8
near() { ls s2rt/*.rts | awk -v d=$1 '{f=$0; sub(/.*\/D/,"",f); sub(/\.rts$/,"",f); e=f-d; if(e<0)e=-e; printf "%.6f %s\n", e, $0}' | sort -n | awk '{print $2}' | head -5; }
at() { D=$1; L=at/D$D.log; : > $L; S=""; for f in $(near $D); do g=at/g/${D}_$(basename $f); ./rtshoot regrid $f $g --M=64 --nodes=$N >> $L 2>&1; S="$S $g"; done; echo "from $S" >> $L
  ./rtshoot predict at/p$D.rts $S --to=$D >> $L 2>&1; echo "predict rc $?" >> $L
  for M in 64 96; do ./rtshoot regrid at/p$D.rts at/r${D}_M$M.rts --M=$M >> $L 2>&1; nice -n 10 ./rtshoot newton at/r${D}_M$M.rts at/s2_D${D}_M$M.rts >> $L 2>&1; echo "M $M rc $? $(date -u +%H:%M:%S)" >> $L; [ -e at/s2_D${D}_M$M.rts ] && cp at/s2_D${D}_M$M.rts at/p$D.rts; done; }
at 4 & at 5 & at 6 & wait; date -u +%H:%M > end3c
