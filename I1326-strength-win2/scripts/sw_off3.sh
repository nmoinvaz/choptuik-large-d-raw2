export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-strength
for D in 27.8642 32.5204 39.11; do
  f=$(ls D:/choptuik-strength-out/states/fin/s3_D${D}_*.txt)
  C:/Users/nathan/Source/venv-i1274/Scripts/python.exe solver/newmath/pull_strength.py switch 3 $D $f --reaction=D:/choptuik-strength-out/reaction --switch=lop_off --start=test --J=60 --M=13 --csv=D:/choptuik-strength-out/sw_off3.csv
done
