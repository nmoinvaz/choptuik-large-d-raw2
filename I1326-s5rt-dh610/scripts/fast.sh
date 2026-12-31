#!/bin/bash
# fast.sh THREADS DIR D START [NOISE]: one solve with f64 factors until the last noise stage, which factors J exactly (--full=1).
# Writes DIR/D.f.rts, DIR/D.f.log and DIR/D.f.time (seconds, peak kB).
THREADS=$1; DIR=$2; D=$3; START=$4; NOISE=${5:-1e-12,1e-16,1e-19}
M=$(awk '$1=="M"{print $2; exit}' "$START")
EXE=${EXE:-/home/nathan/Source/out-s5low/target/quick/rtshoot}
export RAYON_NUM_THREADS=$THREADS OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
mkdir -p "$DIR" || exit 2
opts="--kc=$((2 * M)) --ks=240 --weak=$((2 * M + 32)) --fast=1 --full=1 --iter=${ITER:-16} --noise=$NOISE --tau_c=1e-9 --pass=1e-4 --tol=${TOL:-1e-8}"
echo "$EXE newton $START $DIR/$D.f.rts $opts" > "$DIR/$D.f.log"
t0=$(date +%s)
/usr/bin/time -f "%e s, peak %M kB" nice -n 10 "$EXE" newton "$START" "$DIR/$D.f.rts" $opts >> "$DIR/$D.f.log" 2>&1
c=$?
echo "f $(($(date +%s) - t0)) s exit $c; $(tail -1 "$DIR/$D.f.log")" > "$DIR/$D.f.time"
echo "D $D fast: exit $c $(date -u '+%H:%M')"
exit $c
