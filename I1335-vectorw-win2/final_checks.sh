#!/bin/bash
# every planted check and its control on the committed code, one process at a time; exit codes in final_checks.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-vectorw
PY=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe; o=D:/choptuik-vectorw-out; L=$o/logs/final; BG=$o/in/bg; mkdir -p $L; : > $o/final_checks.txt
run() { n=$1; shift; nice -n 10 $PY solver/newmath/vector_waves.py "$@" > $L/$n.log 2>&1; c=$?; echo "$n | exit $c | $(grep -E 'PASS|FAILED|FAIL\]' $L/$n.log | tail -1 | cut -c1-200)" >> $o/final_checks.txt; }
run eqs eqs; for m in notwist weight shift coord; do run eqs_$m eqs --mutate=$m; done
run mms_psi mms; run mms_omega mms --var=omega; run mms_test mms --type=test; run mms_psi_notwist mms --mutate=notwist; run mms_omega_weight mms --var=omega --mutate=weight
run flat_psi flat; run flat_omega flat --var=omega; run flat_omega_weight flat --var=omega --mutate=weight; run flat_omega_shift flat --var=omega --mutate=shift
run exact exact $BG/*.npz; run exact_notwist exact $BG/*.npz --mutate=notwist; run exact_diss05 exact $BG/*.npz --diss=0.5
run stored stored $BG; run stored_omega stored $BG --var=omega; run stored_notwist stored $BG --mutate=notwist
run resid200 resid200 $o/in/states/first_200.npz; run resid200_notwist resid200 $o/in/states/first_200.npz --mutate=notwist
run second_D4 second $BG/d4hm_D4.0000_M96_nq160.npz 2 --at=-0.677734,1.676369 --grids=200:0.04,240:0.1
run second_notwist second $BG/lift1231_D3.5000_M192_nq240.npz 2 --at=-0.046360,0.075300 --grids=200:0.04 --mutate=notwist
echo done >> $o/final_checks.txt
