#!/bin/sh
cd "$HOME/Source/out-lowcount" || exit 1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
P=$PWD/adapter/target/release/flow_period
wait-arriba log try/solve_3.02_H3.log -p '^SOLVED' --existing --while-pid "$1" || exit 1
S=$PWD/run/states/s1_3.02_H3.txt
cp try/s1_3.02_H3.txt "$S" && cp try/solve_3.02_H3.log run/logs/
nice -n 10 "$P" rates "$S" cfl=5 count=10 > run/rates/s1_3.02_H3.out.part 2>&1
e=$?
nice -n 10 "$P" track "$S" > run/rates/s1_3.02_H3.track
[ $e = 0 ] && mv run/rates/s1_3.02_H3.out.part run/rates/s1_3.02_H3.out
echo "rates 3.02 H3 exit $e"
