#!/bin/bash
# test535b.sh: the walked D 5.35 state (noise 1e-12) solved further at noise 1e-19 with exact factors: does the ragged tail above
# harmonic 16 straighten?
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=12
O=/Users/nathan/Source/out-s5walk
mkdir -p $O/t535b
{
  date -u '+begin %Y-%m-%d %H:%M:%S'
  nice -n 10 gtimeout 3600 /usr/bin/time -l $O/bin/rtl10 newton $O/down6/5.35.rts $O/t535b/5.35.rts --kc=256 --ks=320 --weak=288 \
    --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=1 --accept=1e-6 --iter=8 --noise=1e-12,1e-19 --pass=3e-5 --tol=1e-6 --prior=1e-6 2>&1
  date -u '+end %Y-%m-%d %H:%M:%S'
} > $O/t535b/5.35.log
