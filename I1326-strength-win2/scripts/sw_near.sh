export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-strength
O=D:/choptuik-strength-out
for X in 3:27.8642 3:32.5204 3:39.11 4:34.116 4:38.9488 4:45.6005; do
  SOL=${X%:*}; D=${X#*:}; f=$(ls $O/states/fin/s${SOL}_D${D}_*.txt)
  for SW in none lop_dw; do
    C:/Users/nathan/Source/venv-i1274/Scripts/python.exe solver/newmath/pull_strength.py switch $SOL $D $f --reaction=$O/reaction --switch=$SW --start=solved --J=60 --M=17 --csv=$O/sw_near.csv
  done
done
