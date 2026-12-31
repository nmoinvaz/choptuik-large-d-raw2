#!/bin/sh
# clean.sh THREADS D...: predict D by 1/D from the six 96-point states converted from the log grid (7.5 to 6.25) and solve it
# through noise 1e-19, 1e-22, 1e-24
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shift
opts="--kc=192 --ks=320 --weak=224 --tau_c=1e-9 --pass=3e-5 --tol=3e-5 --full=1 --iter=10 --noise=1e-19,1e-22,1e-24 --curve=1e-14 --fast=1"
from=$(for s in 7.5 7 6.7947 6.6 6.4205 6.25; do echo walk/M96/$s.rts; done | tr '\n' ' ')
mkdir -p clean || exit 2
for D in "$@"; do
    echo "./rtl10 predict clean/start_$D.rts $from --to=$D --by=1/D" > "clean/$D.log"
    nice -n 10 ./rtl10 predict "clean/start_$D.rts" $from --to="$D" --by=1/D > "clean/$D.predict.log" 2>&1 || exit 1
    echo "./rtl10 newton clean/start_$D.rts clean/$D.rts $opts" >> "clean/$D.log"
    nice -n 10 ./rtl10 newton "clean/start_$D.rts" "clean/$D.rts" $opts >> "clean/$D.log" 2>&1
    echo "clean D $D: exit $? $(date -u '+%H:%M')"
done
