#!/bin/bash
# solve.sh: the D 8 state from the prediction through D 6.9, 7 and 7.5 (noise ladder, exact factors).
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=8
O=/Users/nathan/Source/out-s5walk
{
    date -u '+begin %H:%M:%S'
    nice -n 10 gtimeout 3600 $O/bin/rtl10 newton $O/d8/start_8.rts $O/d8/8.rts --kc=192 --ks=320 --weak=224 --fast=1 --iter=10 --noise=1e-12,1e-19,1e-22 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --accept=1e-7 --full=1 2>&1
    echo "exit $?"
    date -u '+end %H:%M:%S'
} > $O/d8/8.log
echo "D8 DONE"
