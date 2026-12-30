#!/bin/sh
# kick.sh NAME STATE E: move the state by E along the weak directions and solve again
cd /Users/nathan/Source/out-low4 || exit 2
export RAYON_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 ./rtf.sh newton $2 probe/$1.rts --kc=192 --ks=240 --weak=224 --fast=1 --iter=8 --noise=1e-12,1e-19 --tau_c=1e-9 --pass=1e-4 --tol=1e-7 --kick=$3 > probe/$1.log 2>&1
echo "exit $?" >> probe/$1.log
