#!/bin/bash
# polish.sh DIR NAME START THREADS [extra rtshoot options]: a solve with exact factors at noise 1e-19 to 1e-26, tolerance 1e-9,
# from a state near the solution. DIR/NAME.rts and DIR/NAME.log. Exit 0 when it says SOLVED at the last stage.
set -u
dir=$1; name=$2; start=$3; threads=$4
shift 4
export RAYON_NUM_THREADS=$threads VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -t $((threads * 14400))
exe=/Users/nathan/Source/out-s5walk/bin/rtl10
opts=(--kc=256 --ks=320 --weak=288 --tau_c=1e-9 --iter=20 --noise=1e-19,1e-22,1e-24,1e-26 --pass=1e-9 --tol=1e-9 --curve=1e-14 "$@")
{
    echo "$exe newton $start $dir/$name.rts.new ${opts[*]}"
    date -u '+begin %Y-%m-%d %H:%M:%S'
    nice -n 10 /usr/bin/time -l "$exe" newton "$start" "$dir/$name.rts.new" "${opts[@]}" 2>&1
    date -u '+end %Y-%m-%d %H:%M:%S'
} > "$dir/$name.log"
[ -f "$dir/$name.rts.new" ] && mv "$dir/$name.rts.new" "$dir/$name.rts"
if grep '^SOLVED' "$dir/$name.log" | grep -qv 'kept'; then
    grep '^SOLVED' "$dir/$name.log"
else
    echo "$dir/$name: not solved"
    exit 1
fi
