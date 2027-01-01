#!/bin/sh
# usage: solve_t4.sh D THREADS   solution 4 at D by the staged Newton of the stored M 128 states, at normal priority
O=C:/Users/nathan/Source/out-waves4; D=$1; export RAYON_NUM_THREADS=$2
cd $O/solve
$O/target/quick/rtshoot.exe newton start_s4_D$D.rts $O/st/s4_D$D.rts --kc=256 --ks=240 --weak=288 --fast=1 --iter=16 --noise=1e-12,1e-16 --tau_c=1e-9 --pass=1e-4 --tol=1e-4 > newton_s4_D${D}_t$2.log 2>&1
echo "newton s4 D $D exit $? $(date -u '+%H:%M:%S'): $(grep -E '^(SOLVED|NOT SOLVED)' newton_s4_D${D}_t$2.log | tail -1 | cut -c1-200)"
