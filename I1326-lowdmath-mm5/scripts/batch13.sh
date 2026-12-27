#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; W="timeout 1500 nice -n 10 $PY tool13/log_colloc.py walk st/t4"
{
$W 12 st/b12_D12_M57_N76_1.3_0.08_1.npz 49 72 --uend=1.3
$W 10 st/b10_D10_M57_N84_1.3_0.0411_1.npz 49 84 --uend=1.3
$W 8.5 st/b85_D8.5_M57_N92_1.3_0.0198_1.npz 57 104 --uend=1.3
$W 8 st/b8_D8_M65_N100_1.3_0.0148_1.npz 57 112 --uend=1.3
echo "exit $?"
} > logs/b13.log 2>&1
