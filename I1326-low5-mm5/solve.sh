#!/bin/sh
# solve.sh THREADS DIR NAME START [more rtshoot options]: DIR/NAME.rts from START, log DIR/NAME.log, peak memory at its end
cd /Users/nathan/Source/out-low5 || exit 2
T=$1 dir=$2 NAME=$3 START=$4
shift 4
export RAYON_NUM_THREADS="$T" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
M=$(grep '^M ' "$START" | cut -d' ' -f2)
FAST=${FAST---fast=1}
nice -n 10 /usr/bin/time -l ./rtl10 newton "$START" "$dir/$NAME.rts" --kc=$((2 * M)) --ks=320 --weak=$((2 * M + 32)) $FAST --iter=10 --noise=1e-12,1e-19 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --accept=1e-7 --full=1 "$@" > "$dir/$NAME.log" 2>&1
code=$?
echo "$NAME exit $code $(date -u '+%H:%M')"
grep -E "^(SOLVED|NOT SOLVED)|moved by|maximum resident" "$dir/$NAME.log" | cut -c1-600
exit "$code"
