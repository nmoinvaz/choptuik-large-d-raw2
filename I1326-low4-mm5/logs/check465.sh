#!/bin/sh
# D 4.65 again: an order-6 start from D >= 4.7, other nodes and other orders of the end series
cd /Users/nathan/Source/out-low4/s4walk/check465 || exit 2
export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
L=${2:-4.65.log}
nice -n 10 ../../rtl10 newton start.rts ${1:-4.65.rts} --kc=240 --ks=200 --weak=288 --fast=1 --iter=16 --noise=${3:-1e-12,1e-16} --full=0 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 > $L 2>&1
echo "exit $?" >> $L
