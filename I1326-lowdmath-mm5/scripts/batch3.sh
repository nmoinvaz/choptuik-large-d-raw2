#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; T="timeout 2400 nice -n 10 $PY"
O=st/b8_D8_M57_N88_1.3_0.0148_1.npz
$T log_colloc.py solve $O 8 57:88:1.3:0.0148:3 57:76:1.3:0.0148:3 --out=st/b8 > logs/bend8_3.log 2>&1
$T log_colloc.py solve $O 8 65:88:1.3:0.0148:1 65:100:1.3:0.0148:1 73:100:1.3:0.0148:1 --out=st/b8 > logs/m8.log 2>&1
$T log_colloc.py solve st/out10_M49_N88_1.5_0.041.npz 10 49:72:1.3:0.0411:1 57:72:1.3:0.0411:1 57:84:1.3:0.0411:1 --out=st/b10 > logs/m10.log 2>&1
$T log_colloc.py solve st/out12_M41_N72_1.5_0.08.npz 12 41:64:1.3:0.08:1 49:64:1.3:0.08:1 57:64:1.3:0.08:1 57:76:1.3:0.08:1 --out=st/b12 > logs/m12.log 2>&1
echo END >> logs/batch3.log
