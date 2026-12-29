export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-strength
for D in 34.116 38.9488 45.6005; do
  f=$(ls D:/choptuik-strength-out/states/fin/s4_D${D}_*.txt)
  C:/Users/nathan/Source/venv-i1274/Scripts/python.exe solver/newmath/pull_strength.py switch 4 $D $f --reaction=D:/choptuik-strength-out/reaction --switch=lop_off --start=test --J=80 --M=13 --csv=D:/choptuik-strength-out/sw_off4_J80.csv
done
