#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; W="timeout 2400 nice -n 10 $PY tool13/log_colloc.py walk st/t4"
wait-arriba log --pattern exit --existing --interval 3s --timeout 15m logs/b13.log > /dev/null 2>&1
{
$W 7 st/v4_D7_M73_N148_1.2_0.00717_n1.npz 65 148 --uend=1.3 --dN=16 --aim=1e-7
$W 7.5 st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz 65 136 --uend=1.3 --aim=1e-7
echo "exit $?"
} > logs/b14.log 2>&1
