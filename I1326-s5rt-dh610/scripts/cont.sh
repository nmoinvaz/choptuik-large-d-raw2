#!/bin/bash
# cont.sh THREADS OUT START [NOISE] [EXTRA...]: one run with exact factors from a solved state, noise levels falling to 1e-26.
# Writes OUT (the state), OUT.log and OUT.time.
THREADS=$1; OUT=$2; START=$3; NOISE=${4:-1e-22,1e-24,1e-26}; shift; shift; shift; shift 2>/dev/null
M=$(awk '$1=="M"{print $2; exit}' "$START")
EXE=${EXE:-/home/nathan/Source/out-s5low/target/quick/rtshoot}
export RAYON_NUM_THREADS=$THREADS OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
mkdir -p "$(dirname "$OUT")" || exit 2
opts="--kc=$((2 * M)) --ks=320 --weak=$((2 * M + 32)) --tau_c=1e-9 --full=1 --iter=${ITER:-16} --noise=$NOISE --curve=1e-14 --pass=1e-9 --tol=1e-9 $*"
echo "$EXE newton $START $OUT $opts" > "$OUT.log"
t0=$(date +%s)
/usr/bin/time -f "%e s, peak %M kB" nice -n 10 "$EXE" newton "$START" "$OUT" $opts >> "$OUT.log" 2>&1
c=$?
echo "exit $c, $(($(date +%s) - t0)) s; $(tail -1 "$OUT.log")" > "$OUT.time"
echo "$OUT: exit $c $(date -u '+%H:%M')"
exit $c
