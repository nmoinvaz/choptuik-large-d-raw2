#!/bin/sh
# D = 4 known cases and controls on solution 1; every "ctl" line must show exit 1
PY=/Users/nathan/Source/venv-1328s4/bin/python
OUT=/Users/nathan/Source/out-sph4
R=$OUT/r1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /Users/nathan/Worktrees/choptuik-large-d/sph4/solver/newmath || exit 2
BG=$R/s1bg/d4hm_D4.0000_M96_nq400.npz
SC="nonspherical_second.py score"
TAB="--table=scalar_waves_rates.csv --D=4 --set=d4hm"
run() { nice -n 10 $PY "$@"; }
rates() { tag=$1; bg=$2; l=$3; x=$4; shift 4; run nonspherical_second.py sw rates $bg $l --refine=0 --B=14 --xmin=$x --csv=$R/$tag.csv "$@" > $R/$tag.log 2>&1; echo "$tag rates exit $?"; }
run $SC $R/s1_l2.csv $TAB --l=2; echo "score s1_l2 exit $?"
rates s1_l3 $BG 3 0.006 --checks=1
run $SC $R/s1_l3.csv $TAB --l=3; echo "score s1_l3 exit $?"
run nonspherical_second.py shiftbg $BG --out=$R/s1bg/d4hm_shift_nq400.npz
rates ctl_shift $R/s1bg/d4hm_shift_nq400.npz 2 0.003 --checks=0
run $SC $R/ctl_shift.csv $TAB --l=2; echo "ctl shiftbg score exit $?"
rates ctl_coupling $BG 2 0.003 --checks=0 --mutate=coupling
run $SC $R/ctl_coupling.csv $TAB --l=2; echo "ctl coupling score exit $?"
rates ctl_wrongl $BG 2 0.003 --checks=0 --wrongl=1
run $SC $R/ctl_wrongl.csv $TAB --l=2; echo "ctl wrongl score exit $?"
S=$OUT/in/rts/I1326-quiet-mm5_s1_D4_M48.rts
RD="nonspherical_second.py road $S --l=2 --guess=-0.0174,0.537 --expect=-0.017388,0.537402"
for m in none shift coupling; do
  if [ $m = none ]; then run $RD --npz=$R/road_s1.npz > $R/road_none.log 2>&1
  else run $RD --npz=$R/road_s1.npz --mutate=$m > $R/road_$m.log 2>&1; fi
  echo "road $m exit $?"
done
date -u '+%Y-%m-%d %H:%M:%S end'
