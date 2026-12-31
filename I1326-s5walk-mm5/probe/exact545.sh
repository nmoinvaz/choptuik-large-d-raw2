#!/bin/bash
# exact545.sh: the walked D 5.45 state solved with exact factors at noise 1e-22 alone, and the same on every second time (two
# harmonic counts are for later): first the lowest singular value and whether the steps shrink
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=12
O=/Users/nathan/Source/out-s5walk
mkdir -p $O/exact
{
  date -u '+begin %Y-%m-%d %H:%M:%S'
  nice -n 10 gtimeout 3600 /usr/bin/time -l $O/bin/rtl10 newton $O/down5/5.45.rts $O/exact/5.45.rts --kc=256 --ks=320 --weak=288 \
    --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=1 --accept=1e-6 --iter=6 --noise=1e-22 --pass=1e-6 --tol=1e-6 --prior=1e-6 2>&1
  date -u '+end %Y-%m-%d %H:%M:%S'
} > $O/exact/5.45.log
