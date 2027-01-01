#!/bin/bash
# try.sh NAME START: the walk recipe with the fast build from START, log mm/try/NAME.log.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=12
cd /Users/nathan/Source/out-s5walk || exit 2
mkdir -p mm/try
nice -n 10 gtimeout 900 mm/target-fast/release/rtshoot newton "$2" mm/try/$1.rts --kc=256 --ks=320 --weak=288 --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=0 --accept=1e-6 --iter=8 --noise=1e-12 --pass=3e-5 --tol=3e-6 --prior=1e-6 > mm/try/$1.log 2>&1
echo "$1 exit $?"
grep -E '^ *start|noise 1e|SOLVED|^rtshoot' mm/try/$1.log | cut -c1-200
