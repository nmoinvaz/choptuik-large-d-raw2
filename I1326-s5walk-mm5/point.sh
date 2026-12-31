#!/bin/bash
# point.sh DIR NAME START exact|fast THREADS [extra rtshoot options]: the two solves of one point on a fixed number of harmonics.
# DIR/NAME.a.rts ends at noise 1e-19, DIR/NAME.rts at 1e-22. Exit 0 when the second says SOLVED.
set -u
dir=$1; name=$2; start=$3; mode=$4; threads=$5
shift 5
export RAYON_NUM_THREADS=$threads VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -t $((threads * 14400))
exe=/Users/nathan/Source/out-s5walk/bin/rtl10
opts=(--kc=256 --ks=320 --weak=288 --tau_c=1e-9 --full=1 --accept=1e-7)
[ "$mode" = fast ] && opts+=(--fast=1)
run() {
    local out=$1 from=$2
    shift 2
    echo "$exe newton $from $out.new ${opts[*]} $*"
    date -u '+begin %Y-%m-%d %H:%M:%S'
    nice -n 10 /usr/bin/time -l "$exe" newton "$from" "$out.new" "${opts[@]}" "$@" 2>&1
    date -u '+end %Y-%m-%d %H:%M:%S'
    [ -f "$out.new" ] && mv "$out.new" "$out"
}
run "$dir/$name.a.rts" "$start" --iter=12 --pass=3e-5 --tol=3e-5 --noise=1e-12,1e-15,1e-17,1e-19 --curve=1e-7 "$@" > "$dir/$name.a.log"
grep -q '^SOLVED' "$dir/$name.a.log" || { echo "$dir/$name: run 1 not solved"; exit 1; }
run "$dir/$name.rts" "$dir/$name.a.rts" --iter=12 --pass=5e-6 --tol=5e-6 --noise=1e-19,1e-22 --curve=1e-14 "$@" > "$dir/$name.log"
grep -q '^SOLVED' "$dir/$name.log" || { echo "$dir/$name: run 2 not solved"; exit 1; }
grep -E '^SOLVED' "$dir/$name.log"
