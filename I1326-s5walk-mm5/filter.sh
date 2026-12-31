#!/bin/bash
# filter.sh IN OUT: the state with its harmonics from 32 up cut away (regrid to 64 points in t and back to 128)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=8
B=/Users/nathan/Source/out-s5walk/bin/rtl10
X=0.042,0.165,0.28,0.385,0.49,0.595,0.7,0.81,0.915
nice -n 10 gtimeout 600 "$B" regrid "$1" "$2.m64" --M=64 --nodes=$X > /dev/null || exit 1
nice -n 10 gtimeout 600 "$B" regrid "$2.m64" "$2" --M=128 --nodes=$X > /dev/null || exit 1
mv "$2.m64" "$2.m64.tmp"
