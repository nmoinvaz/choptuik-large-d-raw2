#!/bin/bash
# walk.sh SOL GRID START_FILE D1 D2 ...   solves each D in turn from the previous solutions (polynomial in D through up to 3)
# GRID is G1, G2 or G3; outputs logs/s<SOL>_<D>_<GRID>_walk.log and sol/s<SOL>_<D>_<GRID>.txt, work files in sol/w<SOL>_<D>.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
P=/home/nathan/Worktrees/choptuik-large-d/five_max/solver/newmath/flow_period/target/release/flow_period
cd /home/nathan/Source/out-five_max
sol=$1; grid=$2; prev=($3); shift 3
case $grid in
 G1) g="n0=20 nn=24 nf=18 k=50";;
 G2) g="n0=26 nn=30 nf=22 k=60";;
 G2n) g="n0=26 nn=30 nf=22 k=60";;
  W32) g="n0=32 nn=24 nf=22 k=50";;
 G3) g="n0=28 nn=36 nf=26 k=64 pieces=24";;
esac
hist=("${prev[@]}")
ulimit -t 40000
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
