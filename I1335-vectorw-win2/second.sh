#!/bin/bash
# the second method at points around the end of growth, then the planted checks with their CSVs; one process at a time
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-vectorw
PY=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe; o=D:/choptuik-vectorw-out; L=$o/logs; BG=$o/in/bg
run() { n=$1; shift; nice -n 10 $PY solver/newmath/vector_waves.py "$@" > $L/$n.log 2>&1; echo "$n exit $? $(date -u '+%H:%M:%S')"; }
at() { awk -F, 'NR==2{print $4","$5}' $o/scan/$1.csv; }
G=200:0.04,240:0.1
S=solver/newmath
run second_v_3.55_l4 second $BG/lift1231_D3.5500_M256_nq240.npz 4 --at=$(at v_m1_D3.55_l4) --grids=$G --csv=$S/vector_waves_second.csv
run second_v_3.5_l6 second $BG/lift1231_D3.5000_M192_nq240.npz 6 --at=$(at v_m1_D3.5_l6) --grids=$G --csv=$S/vector_waves_second.csv
run second_v_3.4_l2 second $BG/lift1231_D3.4000_M192_nq400.npz 2 --at=$(at v_m1_D3.4_l2) --grids=$G --csv=$S/vector_waves_second.csv
run second_v_3.2_l2 second $BG/lift1231_D3.2000_M256_nq400.npz 2 --at=$(at v_m1_D3.2_l2) --grids=$G --csv=$S/vector_waves_second.csv
run second_t_3.55_l2 second $BG/lift1231_D3.5500_M256_nq240.npz 2 --type=test --at=$(at t_m1_D3.55_l2) --grids=$G --csv=$S/vector_waves_second_test.csv
run second_notwist second $BG/lift1231_D3.5000_M192_nq240.npz 2 --at=$(at v_m1_D3.5_l2) --grids=200:0.04 --mutate=notwist
run exact exact $BG/*.npz --csv=$S/vector_waves_exact.csv
run exact_omega exact $BG/lift1231_D3.2000_M256_nq400.npz $BG/lift1231_D3.5000_M192_nq240.npz --var=omega --csv=$S/vector_waves_exact.csv
run stored_csv stored $BG --csv=$S/vector_waves_stored.csv
run resid200_csv resid200 $o/in/states/first_200.npz --csv=$S/vector_waves_resid200.csv
