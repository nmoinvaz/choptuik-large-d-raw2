#!/bin/bash
# nofast.sh: cmp.sh's solves with the fast build and newton's --fast=1 left off, from the same starts, into run/nofast.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=12
M=/Users/nathan/Source/out-s5walk/mm
mkdir -p $M/run/nofast
cd /Users/nathan/Source/out-s5walk || exit 2
for D in 6.6 6.25 6; do
    /usr/bin/time -p -o $M/run/nofast/$D.time nice -n 10 gtimeout 3600 $M/target-fast/release/rtshoot newton $M/run/start_$D.rts $M/run/nofast/$D.rts --kc=256 --ks=320 --weak=288 --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --full=0 --accept=1e-6 --iter=8 --noise=1e-12 --pass=3e-5 --tol=3e-6 --prior=1e-6 > $M/run/nofast/$D.log 2>&1
    echo "exit $?" >> $M/run/nofast/$D.log
    echo "NOFAST D $D $(date -u +%H:%M) $(grep -E '^(SOLVED|NOT SOLVED|rtshoot)' $M/run/nofast/$D.log | cut -c1-120)"
done
echo NOFAST DONE
