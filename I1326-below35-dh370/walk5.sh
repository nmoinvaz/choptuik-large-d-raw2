#!/bin/bash
# walk4.sh SOL D1 D2 ...   continue the walk of a solution down in D on the grid G1 (default spec): each start is the polynomial in D through
# the four states just found (sol/g1_sSOL_D.txt), the first residual of the start goes to logs/resid_all.txt, then the solve (2 threads).
# A failed solve stops the walk.
cd /home/nathan/Source/out-below35
k=$1; shift
if [ -n "$WAITLOG" ]; then wait-arriba log --pattern "SOLVED|NOT SOLVED" --timeout 3500 $WAITLOG > /dev/null 2>&1; rg -q "^  SOLVED" $WAITLOG && echo $WAITSTATE >> sol/walk_s${k}.list; fi
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=2
for d in "$@"; do
  st=$(cat sol/walk_s${k}.list | tail -n 4 | tr '\n' ' ')
  n=s${k}_${d}_G1
  nice -n 10 ./flow_period_new predict sol/pr_$n.txt $st d=$d > logs/pr_$n.log 2>&1 || { echo "predict $n failed" >> logs/done.txt; exit 1; }
  RAYON_NUM_THREADS=1 nice -n 10 ./flow_period_new resid sol/pr_$n.txt > logs/resid_$n.log 2>&1
  echo "$n $(tail -n 1 logs/resid_$n.log)" >> logs/resid_all.txt
  nice -n 10 ./flow_period_new solve sol/pr_$n.txt sol/$n.txt it=14 > logs/$n.log 2>&1
  rc=$?
  echo "$n rc=$rc $(date -u '+%F %H:%M')" >> logs/done.txt
  [ $rc -eq 0 ] || exit 1
  echo sol/$n.txt >> sol/walk_s${k}.list
done
