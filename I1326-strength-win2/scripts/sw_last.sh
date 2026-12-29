export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-strength
O=D:/choptuik-strength-out; P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
run() { f=$(ls $O/states/fin/s$1_D$2_*.txt); $P solver/newmath/pull_strength.py switch $1 $2 $f --reaction=$O/reaction --switch=$3 --start=solved --J=$4 --M=17 --csv=$5 $6; echo "exit $?"; }
run 3 32.5204 none 60 $O/scratch/sw_mutate.csv --mutate=sign
run 3 27.8642 none 80 $O/sw_ref.csv
run 3 27.8642 lop_dw 80 $O/sw_ref.csv
# below the lowest D of the table, where the full pair is already real
run() { f=$(ls $O/states/fin/s$1_D$2_*.txt); $P solver/newmath/pull_strength.py switch $1 $2 $f --reaction=$O/reaction --switch=$3 --start=$4 --J=$5 --M=17 --csv=$O/sw_ref.csv; echo "exit $?"; }
run 3 24.4812 lop_dw 2.09+0.08j 60
run 4 30.5369 lop_dw 1.96+0.095j 80
