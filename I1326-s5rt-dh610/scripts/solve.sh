#!/bin/bash
# solve.sh THREADS DIR D START [KC KS]: the two runs of notes/FIFTH_SOLUTION_RT.md section 10 on START, in DIR.
# run a: noise 1e-12 to 1e-19, curve 1e-7, steps below 3e-5; run b: noise 1e-19 and 1e-22, curve 1e-14, steps below 5e-6.
# J is factored in double-double (--full=1). Writes DIR/D.a.rts, DIR/D.rts, their logs, and DIR/D.time (seconds, peak kB).
THREADS=$1; DIR=$2; D=$3; START=$4
M=$(awk '$1=="M"{print $2; exit}' "$START")
KC=${5:-$((2 * M))}; KS=${6:-320}
EXE=${EXE:-/home/nathan/Source/out-s5low/target/quick/rtshoot}
export RAYON_NUM_THREADS=$THREADS OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
mkdir -p "$DIR" || exit 2
common="--kc=$KC --ks=$KS --weak=$((2 * M + 32)) --tau_c=${TAU_C:-1e-9} --full=1 --iter=16"
A="--pass=3e-5 --tol=3e-5 --noise=${NOISE_A:-1e-12,1e-15,1e-17,1e-19} --curve=1e-7"
B="--pass=5e-6 --tol=5e-6 --noise=${NOISE_B:-1e-19,1e-22} --curve=1e-14"
t0=$(date +%s)
echo "$EXE newton $START $DIR/$D.a.rts $common $A" > "$DIR/$D.a.log"
/usr/bin/time -f "%e s, peak %M kB" nice -n 10 "$EXE" newton "$START" "$DIR/$D.a.rts" $common $A >> "$DIR/$D.a.log" 2>&1
ca=$?
t1=$(date +%s)
if [ $ca -ne 0 ]; then echo "run a D $D: exit $ca $(date -u '+%H:%M')"; echo "a $((t1 - t0)) s exit $ca" > "$DIR/$D.time"; exit 1; fi
echo "$EXE newton $DIR/$D.a.rts $DIR/$D.rts $common $B" > "$DIR/$D.log"
/usr/bin/time -f "%e s, peak %M kB" nice -n 10 "$EXE" newton "$DIR/$D.a.rts" "$DIR/$D.rts" $common $B >> "$DIR/$D.log" 2>&1
cb=$?
t2=$(date +%s)
echo "a $((t1 - t0)) s exit $ca; b $((t2 - t1)) s exit $cb" > "$DIR/$D.time"
echo "D $D: run a exit $ca, run b exit $cb $(date -u '+%H:%M')"
exit $cb
