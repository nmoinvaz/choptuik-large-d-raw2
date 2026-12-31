#!/bin/sh
# fine128.sh THREADS D...: once walk/M128/a/D.rts exists, solve it at noise 1e-24 and record it in walk/M128 if it passes
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shift
opts="--kc=256 --ks=320 --weak=288 --tau_c=1e-9 --pass=3e-5 --tol=3e-5 --full=1 --iter=8 --noise=1e-22,1e-24 --curve=1e-14 --fast=1"
for D in "$@"; do
    d=walk/M128
    /Users/nathan/.local/bin/wait-arriba file "$d/a/$D.rts" --timeout 4h || exit 1
    echo "./rtl10 newton $d/a/$D.rts $d/$D.out.rts $opts" > "$d/$D.log"
    nice -n 10 /usr/bin/time -l ./rtl10 newton "$d/a/$D.rts" "$d/$D.out.rts" $opts >> "$d/$D.log" 2>&1
    echo "D $D at 1e-24: exit $? $(date -u '+%H:%M')"
    /Users/nathan/Source/venv-1336dd/bin/python adopt3.py "$D"
done
echo FINE DONE
