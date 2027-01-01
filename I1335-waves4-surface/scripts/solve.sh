#!/bin/sh
# usage: solve.sh SOL D   a state between two stored ones: rtshoot's predict from the six nearest, then Newton, then its sample
export RAYON_NUM_THREADS=1
O=C:/Users/nathan/Source/out-waves4; X=$O/target/quick/rtshoot.exe; s=$1; D=$2
cd $O/solve
near=$(ls $O/st/s${s}_D*.rts | awk -v D=$D '{n=$0; sub(/.*_D/,"",n); sub(/\.rts$/,"",n); d=n-D; if (d<0) d=-d; print d, $0}' | sort -g | head -6 | awk '{print $2}')
echo "from $near" > from_s${s}_D$D.log
$X predict start_s${s}_D$D.rts $near --to=$D > predict_s${s}_D$D.log 2>&1 || { echo "predict failed"; exit 1; }
case $s in 4) o="--kc=256 --ks=240 --weak=288 --fast=1 --iter=16 --noise=1e-12,1e-16,1e-19 --tau_c=1e-9 --pass=1e-4 --tol=1e-8";; *) o="";; esac
nice -n 10 $X newton start_s${s}_D$D.rts $O/st/s${s}_D$D.rts $o > newton_s${s}_D$D.log 2>&1
r=$?; echo "newton s$s D $D exit $r: $(grep -E '^(SOLVED|NOT SOLVED)' newton_s${s}_D$D.log | tail -1 | cut -c1-200)"
grep -q '^SOLVED' newton_s${s}_D$D.log || exit 1
