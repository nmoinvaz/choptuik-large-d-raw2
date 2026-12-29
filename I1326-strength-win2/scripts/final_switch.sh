export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-strength
O=D:/choptuik-strength-out; P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
f=$(ls $O/states/fin/s3_D32.5204_*.txt)
for m in "" "--mutate=sign"; do
  nice -n 10 $P solver/newmath/pull_strength.py switch 3 32.5204 $f --reaction=$O/reaction --switch=none --start=solved --J=60 --M=17 $m
  echo "exit $? mutate=[$m]"; date -u +%H:%M:%S
done
echo ALLDONE
