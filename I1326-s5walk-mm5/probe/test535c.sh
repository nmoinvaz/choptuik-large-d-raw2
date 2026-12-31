#!/bin/bash
# test535c.sh: as test535b.sh with a goal of 5e-5, so that the first state of the 1e-19 stage is saved, to see its harmonics
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=12
O=/Users/nathan/Source/out-s5walk
mkdir -p $O/t535c
{
  date -u '+begin %Y-%m-%d %H:%M:%S'
  nice -n 10 gtimeout 1800 /usr/bin/time -l $O/bin/rtl10 newton $O/down6/5.35.rts $O/t535c/5.35.rts --kc=256 --ks=320 --weak=288 \
    --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=1 --accept=1e-6 --iter=4 --noise=1e-12,1e-19 --pass=3e-5 --tol=5e-5 --prior=1e-6 2>&1
  date -u '+end %Y-%m-%d %H:%M:%S'
} > $O/t535c/5.35.log
