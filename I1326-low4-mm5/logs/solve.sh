#!/bin/sh
# solve.sh THREADS NAME START [more rtshoot options]: s/NAME.rts from START, log s/NAME.log
cd /Users/nathan/Source/out-low4 || exit 2
T=$1
NAME=$2
START=$3
shift 3
export RAYON_NUM_THREADS="$T" VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 ./rtl10 newton "$START" "s/$NAME.rts" --kc=192 --ks=320 --weak=224 --fast=1 --iter=10 --noise=1e-12,1e-19,1e-26 --tau_c=1e-9 --pass=1e-4 --tol=1e-8 --accept=1e-7 "$@" > "s/$NAME.log" 2>&1
code=$?
echo "$NAME exit $code $(date -u '+%H:%M')"
grep -E "^(SOLVED|NOT SOLVED)|moved by" "s/$NAME.log" | cut -c1-600
exit "$code"
