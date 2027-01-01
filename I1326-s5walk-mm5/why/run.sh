#!/bin/bash
# run.sh NAME START MODE [PRIOR]: one walk-recipe ladder solve from START; MODE fast has newton's --fast=1, exact has not.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=12
M=/Users/nathan/Source/out-s5walk/mm
W=/Users/nathan/Source/out-s5walk/why
cd /Users/nathan/Source/out-s5walk || exit 2
F=; [ "$3" = fast ] && F=--fast=1
/usr/bin/time -p -o $W/$1.time nice -n 10 gtimeout 2400 $M/target-fast/release/rtshoot newton $2 $W/$1.rts --kc=256 --ks=320 --weak=288 --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 $F --full=0 --accept=1e-6 --iter=8 --noise=1e-12 --pass=3e-5 --tol=3e-6 --prior=${4:-1e-6} > $W/$1.log 2>&1
echo "exit $?" >> $W/$1.log
echo "RUN $1 $(date -u +%H:%M) $(grep -E '^(SOLVED|NOT SOLVED|rtshoot)' $W/$1.log | cut -c1-330)"
