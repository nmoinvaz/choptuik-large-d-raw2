#!/bin/bash
# m64.sh: the pool and the walked states down to D 5.375 on 64 points in t into pool64/, then one exact-factor solve at D 5.45
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=12
O=/Users/nathan/Source/out-s5walk
B=$O/bin/rtl10
X=0.042,0.165,0.28,0.385,0.49,0.595,0.7,0.81,0.915
mkdir -p $O/pool64 $O/m64
for f in pool/6.125 pool/6.25 pool/6.35 pool/6.5 pool/6 down2/5.875 down2/5.75 down3/5.6 down3/5.525 down4/5.45 down4/5.375; do
  b=${f##*/}.rts
  nice -n 10 gtimeout 600 $B regrid $O/$f.rts $O/pool64/$b --M=64 --nodes=$X > /dev/null || exit 1
done
{
  date -u '+begin %H:%M:%S'
  nice -n 10 gtimeout 1500 $B newton $O/pool64/5.45.rts $O/m64/5.45.rts --kc=128 --ks=320 --weak=160 --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=1 --accept=1e-7 --iter=10 --noise=1e-12,1e-19,1e-22 --pass=1e-4 --tol=1e-8 --prior=1e-5 2>&1
  date -u '+end %H:%M:%S'
} > $O/m64/5.45.log
