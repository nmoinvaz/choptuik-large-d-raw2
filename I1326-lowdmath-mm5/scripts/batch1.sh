#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; T="timeout 1500 nice -n 10 $PY"
$T log_colloc.py solve st/out12_M41_N48_1.5_0.08.npz 12 41:72:1.5:0.08 --out=st/a12 > logs/time12.log 2>&1
for r in 5 20 35 43; do $T log_colloc.py solve st/out12_M41_N72_1.5_0.08.npz 12 41:72:1.5:0.08 --rank=$r --it=2; echo "rank $r exit $?"; done > logs/rank12.log 2>&1
$T log_colloc.py solve st/out8_M49_N104_1.5_0.0148.npz 8 49:104:1.5:0.0148 57:104:1.5:0.0148 65:104:1.5:0.0148 73:104:1.5:0.0148 73:120:1.5:0.0148 --out=st/s4 > logs/d8.log 2>&1
$T weak.py st/out12_M41_N48_1.5_0.08.npz st/out12_M41_N56_1.5_0.08.npz st/out12_M41_N72_1.5_0.08.npz > logs/weak12.log 2>&1
echo END >> logs/batch1.log
