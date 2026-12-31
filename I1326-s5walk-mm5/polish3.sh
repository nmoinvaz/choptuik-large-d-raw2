#!/bin/bash
# polish3.sh DIR NAME START THREADS mid|end [extra rtshoot options for the first solve]: exact factors throughout.
#   mid: noise 1e-19 and 1e-22 to steps of 5e-6 (DIR/NAME.mid.rts), then the end solve from that state.
#   end: noise 1e-22, 1e-24, 1e-26 to steps of 1e-9 (DIR/NAME.rts).
# Exit 0 when the end solve says SOLVED at its last stage.
set -u
dir=$1; name=$2; start=$3; threads=$4; mode=$5
shift 5
export RAYON_NUM_THREADS=$threads VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -t $((threads * 14400))
exe=/Users/nathan/Source/out-s5walk/bin/rtl10
# the small singular values reach 9e-3 to 2.3e-2 and the bulk starts above 3e-2; more sweeps for the vectors next to it
common=(--kc=256 --ks=320 --weak=288 --tau_c=1e-9 --curve=1e-14 --cut=2.8e-2 --sweeps=4)
run() {
    local to=$1 from=$2 log=$3
    shift 3
    {
        echo "$exe newton $from $to.new ${common[*]} $*"
        date -u '+begin %Y-%m-%d %H:%M:%S'
        nice -n 10 /usr/bin/time -l "$exe" newton "$from" "$to.new" "${common[@]}" "$@" 2>&1
        date -u '+end %Y-%m-%d %H:%M:%S'
    } > "$log"
    [ -f "$to.new" ] && mv "$to.new" "$to"
    grep '^SOLVED' "$log" | grep -qv 'kept'
}
if [ "$mode" = mid ]; then
    run "$dir/$name.mid.rts" "$start" "$dir/$name.mid.log" --iter=16 --noise=1e-19,1e-22 --pass=5e-6 --tol=5e-6 "$@" || { echo "$dir/$name: mid not solved"; exit 1; }
    start=$dir/$name.mid.rts
    set --
fi
run "$dir/$name.rts" "$start" "$dir/$name.log" --iter=20 --noise=1e-22,1e-24,1e-26 --pass=1e-9 --tol=1e-9 "$@" || { echo "$dir/$name: end not solved"; exit 1; }
grep '^SOLVED' "$dir/$name.log"
