export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-strength
O=D:/choptuik-strength-out; P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
f=$(ls $O/states/fin/s4_D30.5369_*.txt)
for z in 2.005+0j 1.97+0.06j; do $P solver/newmath/pull_strength.py switch 4 30.5369 $f --reaction=$O/reaction --switch=lop_dw --start=$z --J=80 --M=17 --csv=$O/sw_real3.csv; echo "exit $?"; done
