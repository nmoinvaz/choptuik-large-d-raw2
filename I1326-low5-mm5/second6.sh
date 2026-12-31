#!/bin/sh
# second6.sh THREADS: D 6 on 128 points with other nodes, series orders and constraint weight, from the first run's state, J in double-double
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
N=0.05,0.14,0.24,0.34,0.44,0.54,0.64,0.74,0.84,0.92
opts="--kc=240 --ks=280 --weak=288 --iter=8 --noise=1e-22,1e-24 --tau_c=1e-8 --pass=3e-5 --tol=3e-5 --full=1 --curve=1e-14"
d=walk/nodes128
nice -n 10 ./rtl10 regrid two128/6.a.rts $d/start_6.rts --M=128 --nodes=$N > $d/6.regrid.log 2>&1 || exit 1
echo "./rtl10 newton $d/start_6.rts $d/6.rts $opts" > $d/6.log
nice -n 10 /usr/bin/time -l ./rtl10 newton $d/start_6.rts $d/6.rts $opts >> $d/6.log 2>&1
echo "D 6 second setting: exit $? $(date -u '+%H:%M')"
