#!/bin/bash
# usage: chain.sh OUTDIR THREADS TOL PREV1 PREV2 PREV3 -- D1 D2 ... ; G1 chain of solution 4 downward: each start is the polynomial in D through the last solved files (newest first)
O=/home/nathan/Source/out-six_low
P=/home/nathan/Worktrees/choptuik-large-d/six_low/solver/newmath/flow_period/target/release/flow_period
export OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=$2
out=$O/$1; tol=$3; shift 3
prev=(); while [ "$1" != "--" ]; do prev+=($1); shift; done; shift
for d in "$@"; do
  nice -n 10 $P predict $out/start_$d.txt ${prev[@]} d=$d > $out/predict_$d.log 2>&1 || { echo "predict failed at $d"; exit 1; }
  nice -n 10 $P solve $out/start_$d.txt $out/s4_${d}_G1.txt tol=$tol it=30 > $out/s4_${d}_G1.log 2>&1
  rc=$?; echo "$d rc=$rc $(tail -n1 $out/s4_${d}_G1.log | cut -c1-120)"
  [ $rc -eq 0 ] || exit $rc
  prev=($out/s4_${d}_G1.txt ${prev[@]:0:2})
done
