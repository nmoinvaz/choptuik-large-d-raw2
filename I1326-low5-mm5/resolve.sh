#!/bin/sh
# resolve.sh THREADS D...: solve the accepted 96-point state at D again, through noise 1e-19, 1e-22, 1e-24
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shift
opts="--kc=192 --ks=320 --weak=224 --tau_c=1e-9 --pass=3e-5 --tol=3e-5 --full=1 --iter=10 --noise=1e-19,1e-22,1e-24 --curve=1e-14 --fast=1"
mkdir -p resolve || exit 2
for D in "$@"; do
    echo "./rtl10 newton walk/M96/$D.rts resolve/$D.rts $opts" > "resolve/$D.log"
    nice -n 10 ./rtl10 newton "walk/M96/$D.rts" "resolve/$D.rts" $opts >> "resolve/$D.log" 2>&1
    echo "resolve D $D: exit $? $(date -u '+%H:%M')"
done
