#!/bin/bash
# walk.sh SOL GRID "START_FILES" D...  each D solved from the polynomial in D through the last (up to 3) files, or from a single file
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=/home/nathan/Source/out-ringfifth/flow_period_bin
cd /home/nathan/Source/out-ringfifth
sol=$1; grid=$2; prev=($3); shift 3
case $grid in
 G1) g="n0=20 nn=24 nf=18 k=50";;
 G2) g="n0=26 nn=30 nf=22 k=60";;
esac
hist=("${prev[@]}")
for d in "$@"; do
  out=sol/w${sol}_${d}_${grid}.txt
  log=logs/s${sol}_${d}_${grid}_walk.log
  if [ ${#hist[@]} -ge 2 ]; then
    n=${#hist[@]}; use=("${hist[@]:$((n>3?n-3:0))}")
    $P predict sol/st_${sol}_${d}_${grid}.txt "${use[@]}" d=$d >> $log.pred 2>&1 && in=sol/st_${sol}_${d}_${grid}.txt
    $P solve $in $out $g > $log 2>&1
  else
    $P solve ${hist[0]} $out d=$d $g > $log 2>&1
  fi
  rc=$?
  echo "$sol $grid $d rc=$rc $(tail -1 $log | cut -c1-120)"
  [ $rc -eq 0 ] || exit 1
  hist+=($out)
done
