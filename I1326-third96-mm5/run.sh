#!/bin/bash
# solution 3 on 96 points in time at D 5, 4.5 and 4.4, from the stored states on 64, with the matching points of the solve at D 4.7
cd ~/Source/out-rt3fine || exit 1; export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1; X=~/Source/out-rt3low/rtl10; S=~/Source/out-rt3low/rtwalk/s3/M64
one() { nice -n 10 $X regrid $S/$1.rts start_$1.rts --M=96 --nodes=0.05,0.14,0.24,0.34,0.44,0.54,0.64,0.74,0.84,0.92 > regrid_$1.log 2>&1
  nice -n 10 $X newton start_$1.rts $1.rts --kc=160 --ks=$2 --weak=224 --fast=1 --iter=8 --noise=1e-12,1e-19,1e-26 --tau_c=1e-8 --pass=1e-4 --tol=1e-8 > $1.log 2>&1; echo "$1 rc $? $(date -u +%H:%M)" >> rc.txt; }
one 4.7 280 & one 4.5 280 & one 5 280 & wait; one 4.4 280; date -u +%H:%M > end
