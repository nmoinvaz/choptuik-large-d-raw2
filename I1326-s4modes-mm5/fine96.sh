#!/bin/bash
# two of the seven zeros again on the 96-point state, three steps each: does the constraint of the mode fall, does the rate hold
cd ~/Source/out-s4modes; export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1; X=~/Source/out-low4/rtl10
one() { nice -n 10 $X modes s4_M96.rts --vectors=v_$1.bin --refine=3 --out=r_$1.bin > refine_$1.log 2>&1; echo "refine $1 rc $? $(date -u +%H:%M)" >> rc96.txt; }
one p96 & one q96 & wait; date -u +%H:%M > end96
