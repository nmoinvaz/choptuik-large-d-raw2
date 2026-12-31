#!/bin/sh
# kick.sh THREADS NAME D KICK: move the converged 96-point state at D by KICK along its weakest directions and solve again at
# noise 1e-24. A solve that determines Delta comes back to it.
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
opts="--kc=192 --ks=320 --weak=224 --tau_c=1e-9 --pass=3e-5 --tol=3e-5 --full=1 --iter=10 --noise=${NOISE:-1e-24} --curve=1e-14 --fast=1 --kick=$4"
echo "./rtl10 newton walk/M96/$3.rts kick/$2.rts $opts" > "kick/$2.log"
nice -n 10 ./rtl10 newton "walk/M96/$3.rts" "kick/$2.rts" $opts >> "kick/$2.log" 2>&1
echo "kick $2 D $3: exit $? $(date -u '+%H:%M')"
