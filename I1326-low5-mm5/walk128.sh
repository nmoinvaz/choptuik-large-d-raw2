#!/bin/sh
# walk128.sh THREADS D...: each D in turn on 128 points, predicted by 1/D from the six states above it in walk/M128/list and
# solved to noise 1e-19. A state is kept in walk/M128/a if it is SOLVED with a top quarter under 1e-7; otherwise the walk stops.
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
shift
opts="--kc=256 --ks=320 --weak=288 --tau_c=1e-9 --pass=3e-5 --tol=3e-5 --full=1 --iter=10 --noise=1e-12,1e-17,1e-19 --curve=1e-8 --fast=1"
for D in "$@"; do
    d=walk/M128/a
    from=$(awk -v D="$D" '$1 > D' walk/M128/list | sort -g -k1,1 | head -6 | cut -d' ' -f2 | tr '\n' ' ')
    nice -n 10 ./rtl10 predict "$d/start_$D.rts" $from --to="$D" --by=1/D > "$d/$D.predict.log" 2>&1 || exit 1
    echo "./rtl10 predict $d/start_$D.rts $from --to=$D --by=1/D" > "$d/$D.log"
    echo "./rtl10 newton $d/start_$D.rts $d/$D.out.rts $opts" >> "$d/$D.log"
    nice -n 10 /usr/bin/time -l ./rtl10 newton "$d/start_$D.rts" "$d/$D.out.rts" $opts >> "$d/$D.log" 2>&1
    code=$?
    top=$(grep -E '^SOLVED' "$d/$D.log" | sed -E 's/.*top quarter of harmonics ([0-9.e+-]+).*/\1/')
    echo "D $D to 1e-19: exit $code top $top $(date -u '+%H:%M')"
    [ $code -eq 0 ] && awk -v t="$top" 'BEGIN { exit !(t != "" && t + 0 < 1e-7) }' || { echo "WALK STOPS at D $D"; exit 1; }
    mv "$d/$D.out.rts" "$d/$D.rts"
    echo "$D $d/$D.rts" >> walk/M128/list
done
echo WALK DONE
