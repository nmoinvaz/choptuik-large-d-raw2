#!/bin/sh
# second.sh THREADS D...: each walk point of walk/M96 again on 96 points with other nodes, series orders and constraint weight
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shift
N=0.05,0.14,0.24,0.34,0.44,0.54,0.64,0.74,0.84,0.92
opts="--kc=240 --ks=280 --weak=224 --iter=6 --noise=1e-24 --tau_c=1e-8 --pass=3e-5 --tol=3e-5 --full=1 --curve=1e-14"
for D in "$@"; do
    d=walk/nodes96
    nice -n 10 ./rtl10 regrid "walk/M96/$D.rts" "$d/start_$D.rts" --M=96 --nodes=$N > "$d/$D.regrid.log" 2>&1 || exit 1
    echo "./rtl10 newton $d/start_$D.rts $d/$D.rts $opts" > "$d/$D.log"
    nice -n 10 /usr/bin/time -l ./rtl10 newton "$d/start_$D.rts" "$d/$D.rts" $opts >> "$d/$D.log" 2>&1
    echo "D $D second setting: exit $? $(date -u '+%H:%M')"
    /Users/nathan/Source/venv-1336dd/bin/python second.py "$D" $N
done
echo SECOND DONE
