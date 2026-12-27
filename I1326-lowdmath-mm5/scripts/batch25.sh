#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; W="timeout 3600 nice -n 10 $PY tool4/log_chain.py"
{
date -u +%H:%M:%S
$W walk st/p4 7,6.6,6.3 st/t4_D10_M57_N96_1.3_0.0413_n1.npz,st/t4_D8.5_M65_N116_1.3_0.0206_n1.npz,st/t4_D8_M65_N124_1.3_0.0153_n1.npz,st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz
date -u +%H:%M:%S
echo "exit $?"
} > logs/b25.log 2>&1
