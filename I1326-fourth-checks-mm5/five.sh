#!/bin/bash
# solution 4 at D 5 on 128 points, from the stored state on 96
cd ~/Source/out-s4rev; export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1
nice -n 8 ~/Source/out-low4/rtl10 regrid ~/Source/out-low4/s4walk/M96/5.rts start_5.rts --M=128 --nodes=0.048,0.165,0.28,0.385,0.49,0.595,0.7,0.8,0.91 > regrid_5.log 2>&1
nice -n 8 ~/Source/out-low4/rtl10 newton start_5.rts 5.rts --kc=256 --ks=240 --weak=288 --fast=1 --iter=16 --noise=1e-12,1e-16,1e-19 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 > five.log 2>&1; echo "five rc $? $(date -u +%H:%M)" > end5
