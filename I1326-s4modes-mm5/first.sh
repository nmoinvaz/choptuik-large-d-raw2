#!/bin/bash
# the first zero again: a finer scan of its interval, and Newton from three other random vectors, eight steps each
cd ~/Source/out-s4modes; export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1; X=~/Source/out-low4/rtl10
one() { nice -n 10 $X modes s4_M64.rts --vectors=v_f$1.bin --refine=8 --out=r_f$1.bin > refine_f$1.log 2>&1; echo "refine f$1 rc $? $(date -u +%H:%M)" >> rcf.txt; }
( nice -n 10 $X modes s4_M64.rts --scan=0.605,0.645,9 > scan64_f.log 2>&1; echo "scan f rc $? $(date -u +%H:%M)" >> rcf.txt ) & one 2 & one 3 & one 4 & wait; date -u +%H:%M > endf
