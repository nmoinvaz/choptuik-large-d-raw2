#!/bin/sh
# usage: polish.sh SOL D NQ NT L XMIN DXI...   Newton on the stored state solve/stored_sSOL_DD.rts, its sample, then one damped run per DXI
export RAYON_NUM_THREADS=1
O=C:/Users/nathan/Source/out-waves4; s=$1; D=$2; nq=$3; nt=$4; l=$5; xmin=$6; shift 6
cd $O/solve
nice -n 10 $O/target/quick/rtshoot.exe newton stored_s${s}_D$D.rts $O/st/s${s}_D$D.rts > newton_s${s}_D$D.log 2>&1
echo "newton s$s D $D exit $?: $(grep -E '^(SOLVED|NOT SOLVED)' newton_s${s}_D$D.log | tail -1 | cut -c1-200)" > $O/logs/48_polish_s${s}_D$D.log
grep -q '^SOLVED' newton_s${s}_D$D.log || exit 1
sh $O/job.sh 49_sample_s${s}_D$D waves_higher.py sample $O/st/s${s}_D$D.rts --out=$O/bg --Nq=$nq --Nt=$nt || exit 1
for dxi in "$@"; do
  n=s${s}_D${D}_nq${nq}_l${l}_dxi${dxi}_diss1000
  sh $O/job.sh 54z_$n ring_waves.py rates $O/bg/s${s}_D${D}_nq${nq}.npz $l --cfl=0.2 --dxi=$dxi --nochecks --diss=1000 --xmin=$xmin --iters=9 --csv=$O/rw/$n.csv
done
