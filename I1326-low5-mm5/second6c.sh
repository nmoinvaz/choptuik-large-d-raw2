#!/bin/sh
# second6c.sh THREADS: the second setting of D 6 again, from its own converged state
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
N=0.05,0.14,0.24,0.34,0.44,0.54,0.64,0.74,0.84,0.92
opts="--kc=240 --ks=280 --weak=288 --iter=8 --noise=1e-22 --tau_c=1e-8 --pass=5e-6 --tol=5e-6 --full=1 --curve=1e-14"
d=walk/nodes128
echo "./rtl10 newton $d/6.rts $d/6c.rts $opts" > $d/6c.log
nice -n 10 /usr/bin/time -l ./rtl10 newton $d/6.rts $d/6c.rts $opts >> $d/6c.log 2>&1
echo "D 6 second setting again: exit $? $(date -u '+%H:%M')"
