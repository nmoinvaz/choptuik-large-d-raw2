#!/bin/bash
# m96.sh: D 5.45 on 96 points in t, from the walked state on 128, with exact factors down to noise 1e-22
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=12
O=/Users/nathan/Source/out-s5walk
B=$O/bin/rtl10
X=0.042,0.165,0.28,0.385,0.49,0.595,0.7,0.81,0.915
mkdir -p $O/m96
nice -n 10 gtimeout 600 $B regrid $O/down4/5.45.rts $O/m96/5.45.start.rts --M=96 --nodes=$X > /dev/null || exit 1
{
  date -u '+begin %H:%M:%S'
  nice -n 10 gtimeout 2400 $B newton $O/m96/5.45.start.rts $O/m96/5.45.rts --kc=192 --ks=320 --weak=224 --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=1 --accept=1e-6 --iter=10 --noise=1e-12,1e-19,1e-22 --pass=3e-5 --tol=1e-6 --prior=1e-5 2>&1
  date -u '+end %H:%M:%S'
} > $O/m96/5.45.log
