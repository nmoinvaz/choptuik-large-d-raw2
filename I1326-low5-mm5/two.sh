#!/bin/sh
# two.sh THREADS M D FROM...: predict D by 1/D from the states FROM (all on M points) and solve it in two runs, J factored in
# double-double: noise 1e-12 to 1e-19, then 1e-19 to 1e-24
cd /Users/nathan/Source/out-low5 || exit 2
export RAYON_NUM_THREADS="$1" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
M=$2; D=$3; shift 3
case $M in
96) g="--kc=192 --ks=320 --weak=224";;
128) g="--kc=256 --ks=320 --weak=288";;
*) exit 2;;
esac
base="$g --tau_c=1e-9 --pass=3e-5 --tol=3e-5 --full=1 --iter=16"
d=two$M
mkdir -p $d || exit 2
echo "./rtl10 predict $d/start_$D.rts $* --to=$D --by=1/D" > "$d/$D.a.log"
nice -n 10 ./rtl10 predict "$d/start_$D.rts" "$@" --to="$D" --by=1/D > "$d/$D.predict.log" 2>&1 || exit 1
run() { # NAME IN OUT OPTIONS
    echo "./rtl10 newton $2 $3 $base $4" >> "$d/$D.$1.log"
    nice -n 10 /usr/bin/time -l ./rtl10 newton "$2" "$3" $base $4 >> "$d/$D.$1.log" 2>&1
    code=$?
    echo "two D $D M $M run $1: exit $code $(date -u '+%H:%M')"
    return $code
}
run a "$d/start_$D.rts" "$d/$D.a.rts" "--noise=1e-12,1e-15,1e-17,1e-19 --curve=1e-7" || exit 1
run b "$d/$D.a.rts" "$d/$D.rts" "--noise=1e-19,1e-22,1e-24 --curve=1e-14"
