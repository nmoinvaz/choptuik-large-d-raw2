#!/bin/bash
# swrev.sh: reruns the scalar-wave branch's checks, controls and one or two rates per l on another machine; writes rc.txt and end_swrev (dh370)
O=$HOME/Source/out-swrev; W=$HOME/Worktrees/choptuik-large-d/scalarw-rev; PY=$HOME/Source/venv-1326k/bin/python
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1; mkdir -p $O/bg $O/csv; cd $W/solver/newmath || { echo "no worktree" > $O/end_swrev; exit 1; }
: > $O/rc.txt; S="nice -n 5 $PY -W ignore scalar_waves.py"
go() { n=$1; shift; "$@" > $O/$n.log 2>&1; echo "$n rc $? fails $(grep -c FAIL $O/$n.log) $(date -u +%H:%M)" >> $O/rc.txt; }
for f in d39c_D3.9500_M96 d39c_D3.9000_M96 d39b_D3.9500_M64 d4hm_D4.0000_M96 lowDhm_D3.6500_M96 lift1231_D3.5000_M192 lift1231_D3.5500_M256 lift1231_D3.6000_M160; do
  go sample_$f $PY light_rays.py sample $O/in/$f.npz --out=$O/bg --Nq=400 --refine=20 & [ $(jobs -r | wc -l) -ge 6 ] && wait
done
go sample_lift1231_D5.0000_M96 $PY light_rays.py sample $O/in/lift1231_D5.0000_M96.npz --out=$O/bg --Nq=160 --refine=20 &
wait; ls $O/bg > $O/bg.txt; B=$O/bg
lane1() {
  go eqs $S eqs; for m in chat coupling nodamp; do go eqs_$m $S eqs --mutate=$m; done
  go mms $S mms; go mms_chat $S mms --mutate=chat
  go bg $S bg $B/d4hm_D4.0000_M96_nq400.npz $B/d39c_D3.9500_M96_nq400.npz $B/lift1231_D3.5000_M192_nq400.npz $B/lift1231_D3.5500_M256_nq400.npz; go bg_norm $S bg $B/d4hm_D4.0000_M96_nq400.npz --mutate=norm
  go flat $S flat --dxi=0.02; go flat_chat $S flat --dxi=0.02 --n=2 --mutate=chat; go flat_angular $S flat --dxi=0.02 --n=2 --mutate=angular
  go plant $S plant $B/d4hm_D4.0000_M96_nq400.npz 2; go plant_eps0 $S plant $B/d4hm_D4.0000_M96_nq400.npz 2 --eps=0; go plant_chat $S plant --mutate=chat
}
lane2() {
  go truths $S truths scalar_waves_planted.csv scalar_waves_rates.csv --l1=scalar_waves_l1.csv --gauge=scalar_waves_gauge.csv
  go truths_ends $S truths scalar_waves_control.csv --l1=scalar_waves_l1.csv --gauge=scalar_waves_gauge.csv
  go truths_gauge $S truths scalar_waves_planted.csv scalar_waves_rates.csv --l1=scalar_waves_l1.csv --gauge=scalar_waves_gauge_control.csv
  go plot $PY plot_scalar_waves.py --check; go plot_rate $PY plot_scalar_waves.py --check --mutate=rate
  go cross $S cross m1=scalar_waves_rates.csv m2=scalar_waves_m2.csv --csv=$O/csv/cross.csv; go cross_same cmp scalar_waves_cross.csv $O/csv/cross.csv
  go gauge $S gauge $B/lift1231_D5.0000_M96_nq160.npz --csv=$O/csv/gauge.csv; go l1 $S rates $B/lift1231_D5.0000_M96_nq160.npz 1 --checks=0 --csv=$O/csv/l1.csv
}
r() { n=$1; f=$2; l=$3; shift 3; go $n $S rates $B/$f.npz $l --checks=0 --csv=$O/csv/$n.csv "$@"; }
lane3() { r l2_D3.95 d39c_D3.9500_M96_nq400 2; r l2_D3.9 d39c_D3.9000_M96_nq400 2; r l2_D3.95_seed7 d39c_D3.9500_M96_nq400 2 --seed=7; }
lane4() { r l2_D4 d4hm_D4.0000_M96_nq400 2; r l3_D4 d4hm_D4.0000_M96_nq400 3; r l2_D3.95_noflip d39c_D3.9500_M96_nq400 2 --mutate=noflip; r l2_D3.95_coupling d39c_D3.9500_M96_nq400 2 --mutate=coupling; }
lane5() { r l3_D3.65 lowDhm_D3.6500_M96_nq400 3; r l4_D3.6 lift1231_D3.6000_M160_nq400 4; r l4_D3.65 lowDhm_D3.6500_M96_nq400 4; r l6_D3.55 lift1231_D3.5500_M256_nq400 6; }
lane6() { r l8_D3.5 lift1231_D3.5000_M192_nq400 8 --refine=0 --dxi=0.01; r l2_D3.5 lift1231_D3.5000_M192_nq400 2; r l2_D3.95_M64 d39b_D3.9500_M64_nq400 2 --refine=0; }
for i in 1 2 3 4 5 6; do lane$i & done; wait
echo "done $(grep -c ' rc ' $O/rc.txt) of 49 $(date -u +%H:%M)" > $O/end_swrev
