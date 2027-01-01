#!/bin/bash
# walk.sh SOL GRID "START_FILES" D1 D2 ...   solves each D in turn from the previous solutions (polynomial in D through up to 3)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=4
P=/home/nathan/Source/out-ringfix/bin/flow_period
cd /home/nathan/Source/out-ringfix
sol=$1; grid=$2; prev=($3); shift 3
case $grid in
 G1) g="n0=20 nn=24 nf=18 k=50";;
 G2) g="n0=26 nn=30 nf=22 k=60";;
esac
hist=("${prev[@]}")
for d in "$@"; do
  out=sol/w${sol}_${d}_${grid}.txt
  log=logs/s${sol}_${d}_${grid}_walk.log
  n=${#hist[@]}; use=("${hist[@]:$((n>3?n-3:0))}")
  $P predict sol/st_${sol}_${d}_${grid}.txt "${use[@]}" d=$d >> $log.pred 2>&1 || exit 1
  nice -n 10 $P solve sol/st_${sol}_${d}_${grid}.txt $out $g > $log 2>&1
  rc=$?
  echo "$sol $grid $d rc=$rc $(tail -1 $log | cut -c1-120)"
  [ $rc -eq 0 ] || exit 1
  hist+=($out)
done
