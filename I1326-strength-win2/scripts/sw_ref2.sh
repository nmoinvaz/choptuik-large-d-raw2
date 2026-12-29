export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-strength
O=D:/choptuik-strength-out; P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
run() { f=$(ls $O/states/fin/s$1_D$2_*.txt); $P solver/newmath/pull_strength.py switch $1 $2 $f --reaction=$O/reaction --switch=$3 --start=$4 --J=80 --M=17 --csv=$O/sw_ref.csv; }
for D in 34.116 38.9488 45.6005; do for SW in none lop_dw; do run 4 $D $SW solved; done; done
for D in 27.8642 32.5204 39.11; do
  z=$(awk -F, -v D=$D '$2==D && $9==1.0 {printf "%s%+.9fj", $10, $11}' $O/sw_off3.csv)
  run 3 $D lop_off $z
done
for SW in none lop_dw; do run 3 27.8642 $SW solved; done
