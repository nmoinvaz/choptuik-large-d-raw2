#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; Q=st/t4_D10_M57_N96_1.3_0.0413_n1.npz,st/t4_D8.5_M65_N116_1.3_0.0206_n1.npz,st/t4_D8_M65_N124_1.3_0.0153_n1.npz,st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz
{
timeout 100 nice -n 10 $PY tool4/log_chain.py solve $Q 7.2426 49:3x28+52:1.3:auto:n1:0.4 --show --it=5
timeout 100 nice -n 10 $PY tool4/log_colloc.py solve $Q 7.2426 49:116:1.3:auto:n1 --show --it=5
timeout 100 nice -n 10 $PY tool4/log_colloc.py solve $Q 7.2426 49:116:1.2:auto:n1 --show --it=5
echo "exit $?"
} > logs/b26.log 2>&1
