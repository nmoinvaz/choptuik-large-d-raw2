#!/bin/sh
# d6.sh THREADS NAME D: predict D by 1/D from the six states solved at 1e-24 above it (walk/M128/from96, plus walk/M128/list2) and
# solve it on 128 points down to noise 1e-24
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
from=$( { for s in 6.125 6.25 6.35 6.5 6.6 6.7; do echo "$s walk/M128/from96/$s.rts"; done; cat walk/M128/list2 2>/dev/null; } |
        awk -v D="$3" '$1 > D' | sort -g -k1,1 | head -6 | cut -d' ' -f2 | tr '\n' ' ')
d=fine/$2
mkdir -p "$d" || exit 2
opts="--kc=256 --ks=320 --weak=288 --tau_c=1e-9 --pass=3e-5 --tol=3e-5 --full=1 --iter=12 --noise=1e-17,1e-22,1e-24 --curve=1e-14 --fast=1"
nice -n 10 ./rtl10 predict "$d/start_$3.rts" $from --to="$3" --by=1/D > "$d/$3.predict.log" 2>&1 || exit 1
echo "./rtl10 predict $d/start_$3.rts $from --to=$3 --by=1/D" > "$d/$3.log"
echo "./rtl10 newton $d/start_$3.rts $d/$3.rts $opts" >> "$d/$3.log"
nice -n 10 /usr/bin/time -l ./rtl10 newton "$d/start_$3.rts" "$d/$3.rts" $opts >> "$d/$3.log" 2>&1
echo "D $3 ($2) to 1e-24: exit $? $(date -u '+%H:%M')"
