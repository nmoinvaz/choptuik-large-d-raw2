#!/bin/bash
# the sign of det M at real rates 0.25 to 4.50 in steps of 0.05, solution 4 at D 4 cut to 64 points
cd ~/Source/out-s4modes; export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1
one() { nice -n 10 ~/Source/out-low4/rtl10 modes s4_M64.rts --scan=$1,$2,$3 > scan64_$4.log 2>&1; echo "$4 rc $? $(date -u +%H:%M)" >> rc.txt; }
one 0.25 1.65 29 a & one 1.70 3.10 29 b & one 3.15 4.55 29 c & wait; date -u +%H:%M > end64
