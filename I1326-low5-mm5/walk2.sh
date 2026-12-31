#!/bin/sh
# walk2.sh THREADS: walk down on 128 points to 5.75, 5.5, 5.25 and 5. Each step is the largest of 1/8, 3/32, 1/16, 1/32 whose start,
# predicted by 1/D from the seven states above it in walk/M128/list, has a residual under 3e-5; it is solved to noise 1e-19 and
# kept in walk/M128/a if SOLVED with a top quarter under 1e-7. A failed step is tried once more at half the length, then the walk stops.
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
opts="--kc=256 --ks=320 --weak=288 --tau_c=1e-9 --pass=3e-5 --tol=3e-5 --full=1 --iter=10 --noise=1e-12,1e-17,1e-19 --curve=1e-8 --fast=1"
d=walk/M128/a
limit=0.125
start() { # D: predict the start into $d/start_D.rts and set F to its largest residual
    from=$(awk -v D="$1" '$1 > D' walk/M128/list | sort -g -k1,1 | head -7 | cut -d' ' -f2 | tr '\n' ' ')
    nice -n 10 ./rtl10 predict "$d/start_$1.rts" $from --to="$1" --by=1/D > "$d/$1.predict.log" 2>&1 || exit 1
    nice -n 10 ./rtl10 resid "$d/start_$1.rts" --kc=256 --ks=320 > "$d/$1.resid.log" 2>&1
    F=$(sed -nE 's/.*max\|F\| ([0-9.e+-]+);.*/\1/p' "$d/$1.resid.log")
}
for T in 5.75 5.5 5.25 5; do
    while :; do
        low=$(sort -g -k1,1 walk/M128/list | head -1 | cut -d' ' -f1)
        awk -v a="$low" -v b="$T" 'BEGIN { exit !(a > b) }' || break
        for h in 0.125 0.09375 0.0625 0.03125; do
            awk -v h="$h" -v l="$limit" 'BEGIN { exit !(h <= l) }' || continue
            D=$(awk -v a="$low" -v h="$h" -v b="$T" 'BEGIN { x = a - h; if (x < b) x = b; printf "%.10g", x }')
            start "$D"
            awk -v F="$F" 'BEGIN { exit !(F != "" && F + 0 < 3e-5) }' && break
        done
        echo "./rtl10 predict $d/start_$D.rts $from --to=$D --by=1/D" > "$d/$D.log"
        echo "./rtl10 newton $d/start_$D.rts $d/$D.out.rts $opts" >> "$d/$D.log"
        nice -n 10 /usr/bin/time -l ./rtl10 newton "$d/start_$D.rts" "$d/$D.out.rts" $opts >> "$d/$D.log" 2>&1
        code=$?
        top=$(grep -E '^SOLVED' "$d/$D.log" | sed -E 's/.*top quarter of harmonics ([0-9.e+-]+).*/\1/')
        echo "D $D step from $low start $F to 1e-19: exit $code top $top $(date -u '+%H:%M')"
        if [ $code -eq 0 ] && awk -v t="$top" 'BEGIN { exit !(t != "" && t + 0 < 1e-7) }'; then
            mv "$d/$D.out.rts" "$d/$D.rts"
            echo "$D $d/$D.rts" >> walk/M128/list
            limit=0.125
        else
            [ "$limit" = 0.125 ] || { echo "WALK STOPS at D $D"; exit 1; }
            limit=$(awk -v a="$low" -v b="$D" 'BEGIN { printf "%.10g", (a - b) / 2 }')
            mkdir -p walk/void && mv "$d/$D.log" "walk/void/a_$D.failed.log"
        fi
    done
done
echo WALK DONE
