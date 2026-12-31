#!/bin/bash
# the seven zeros refined from random vectors by Newton's method, five steps each
cd ~/Source/out-s4modes; export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1; X=~/Source/out-low4/rtl10
one() { nice -n 10 $X modes s4_M64.rts --vectors=v_$1.bin --refine=5 --out=r_$1.bin > refine_$1.log 2>&1; echo "refine $1 rc $? $(date -u +%H:%M)" >> rcr.txt; }
one a & one b & one c & wait; date -u +%H:%M > endr
