#!/bin/bash
# lane C of mb5.sh again, with larger blocks: b2's fields and pilot (J 84), then b1's lines (J 72), then b2's
cd /Users/nathan/Source/out-361/mb4 || exit 1; P=/Users/nathan/Source/venv-1128m/bin/python; N=/Users/nathan/Source/out-361/nk; export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; date -u > mb7.rc
line(){ # FIELDS NAME RE FROM TO R M2 J
  nice -n 10 $P -u mode_box.py run $1 $8 31 --re=$3 --from=$4 --to=$5 --r=$6 --rmax=0.13 --M2=$7 --dm=26 --procs=4 --out=$2.jsonl > $2.log 2>&1; echo "line $2 rc $? $(date -u +%H:%M)" >> mb7.rc; }
setup(){ # NAME LO HI J
  nice -n 10 $P sub_box.py 1/2000 13/10000 9 $N/box2p 60 31 $2 $3 $N/box2$1 > sub_$1.log 2>&1; rc=$?; echo "sub $1 rc $rc" >> mb7.rc; [ $rc = 0 ] || return 1
  nice -n 10 $P mode_box.py fields $2 $3 9 $N/box2$1 60 31 f2$1.npz --radius=2e-14 --Kf=16 --Ny=12 --dN=80 --rho=41/1024 --Jc=130 --Mc=71 --M2=101 --procs=4 > f2$1.log 2>&1; rc=$?; echo "fields $1 rc $rc" >> mb7.rc; [ $rc = 0 ] || return 1
  for m in ok half energy; do a=""; [ $m = ok ] || a="--mutate=$m"; ( nice -n 10 $P mode_box.py check f2$1.npz 30 17 $a > c2$1_$m.log 2>&1; echo "check $1 $m rc $?" >> mb7.rc ) & done; wait
  for r in -0.1 1.5; do nice -n 10 $P mode_box.py sides f2$1.npz 60 31 --re=$r > sides2$1_$r.log 2>&1; echo "sides $1 $r rc $?" >> mb7.rc; done
  nice -n 10 $P -u mode_box.py run f2$1.npz $4 31 --re=-0.1 --from=3.70 --to=3.72 --r=0.01 --rmax=0.13 --one=1 --M2=91 --dm=26 --procs=4 --out=pilot_$1J$4.jsonl > pilot_$1J$4.log 2>&1; rc=$?; echo "pilot $1J$4 rc $rc $(date -u +%H:%M)" >> mb7.rc; return $rc; }
left(){ # NAME J
  line f2$1.npz $1_m01_5 -0.1 3.63 3.83 0.012 91 $2; line f2$1.npz $1_m01_4 -0.1 3.35 3.63 0.024 91 $2; line f2$1.npz $1_m01_3 -0.1 2.74 3.35 0.05 91 $2; line f2$1.npz $1_m01_1 -0.1 0 1.4 0.09 71 $2; line f2$1.npz $1_m01_2 -0.1 1.4 2.74 0.09 91 $2; }
setup b2 11/10000 13/10000 84; two=$?; echo "b2 pilot end" >> mb7.rc
line f2b1.npz b1_p15 1.5 0 3.83 0.09 71 72; left b1 72
if [ $two = 0 ]; then line f2b2.npz b2_p15 1.5 0 3.83 0.09 71 84; left b2 84; fi
echo "mb7 end $(date -u +%H:%M)" >> mb7.rc
