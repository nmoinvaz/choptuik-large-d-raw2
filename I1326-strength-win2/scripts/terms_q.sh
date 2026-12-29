export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-strength
O=D:/choptuik-strength-out; L=$O/states/law; S=$O/states/I1326-slopeproof-sprite/states; P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
wait-arriba proc --full 'terms_h\.csv' --timeout 40m
$P solver/newmath/pull_strength.py slope $L/mid/n12.txt $L/m41/n16.txt --J=120 --M=29 --csv=$O/terms_j.csv
$P solver/newmath/pull_strength.py slope $S/n2.txt $S/n3.txt $S/n4.txt $S/n5.txt --J=104 --M=29 --csv=$O/terms_i.csv
