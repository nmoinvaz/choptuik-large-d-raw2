#!/bin/sh
# m.sh NAME STATE M NODES NOISE: the state on M harmonics, solved again, 3 threads
cd /Users/nathan/Source/out-low4 || exit 2
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
./rtl10 regrid $2 probe/$1.start --M=$3 --nodes=$4 > probe/$1.regrid.log 2>&1 || exit 2
nice -n 10 ./rtf.sh newton probe/$1.start probe/$1.rts --kc=$((2 * $3)) --ks=240 --weak=$((2 * $3 + 32)) --fast=1 --iter=10 --noise=$5 --tau_c=1e-9 --pass=1e-4 --tol=1e-7 > probe/$1.log 2>&1
echo "exit $?" >> probe/$1.log
