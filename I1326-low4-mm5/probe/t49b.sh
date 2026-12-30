#!/bin/sh
cd /Users/nathan/Source/out-low4 || exit 2
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
exec nice -n 10 /usr/bin/time -l ./rtl10 newton s4walk/M96/pre_4.9.rts probe/4.9b.rts --kc=192 --ks=240 --weak=224 --fast=1 --iter=8 --noise=1e-12,1e-19 --full=1 --tau_c=1e-9 --pass=1e-4 --tol=1e-8
