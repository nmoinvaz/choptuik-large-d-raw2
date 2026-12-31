#!/bin/bash
# the first zero on the 96-point state: does its constraint fall
cd ~/Source/out-s4modes; export RAYON_NUM_THREADS=8 VECLIB_MAXIMUM_THREADS=1
nice -n 10 ~/Source/out-low4/rtl10 modes s4_M96.rts --vectors=v_g96.bin --refine=3 --out=r_g96.bin > refine_g96.log 2>&1; echo "refine g96 rc $? $(date -u +%H:%M)" >> rc96.txt; date -u +%H:%M > endg96
