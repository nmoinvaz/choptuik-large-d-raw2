export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-strength
O=D:/choptuik-strength-out; L=$O/states/law; P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
wait-arriba log $O/logs/terms_q.log -p '^solution 5|Traceback' --existing --timeout 120m
wait-arriba proc --full 'terms_i\.csv' --timeout 20m
$P solver/newmath/pull_strength.py slope $L/cnt2/n11.txt $L/mid/n14.txt --J=120 --M=29 --csv=$O/terms_k.csv
