#!/bin/sh
# run.sh D: start from the six states around the gap, Newton's method, then the summary line
cd ~/Source/out-split; D=$1; R=~/Source/out-low4/rtl10; export RAYON_NUM_THREADS=2
$R predict start_$D.rts in/3.0475.rts in/3.2.rts in/3.028.rts in/3.02.rts in/3.3.rts in/3.5.rts --to=$D --by=eps > $D.log 2>&1
nice -n 10 $R newton start_$D.rts $D.rts --kc=192 --ks=200 --weak=216 --fast=1 --iter=24 --noise=1e-12,1e-16,1e-19 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --full=1 >> $D.log 2>&1
tail -n 1 $D.log | cut -c1-260
