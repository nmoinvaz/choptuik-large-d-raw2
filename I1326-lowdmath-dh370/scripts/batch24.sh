#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; PY=~/Source/venv-1326k/bin/python; W="timeout 2400 nice -n 10 $PY tool4/log_chain.py"; Z=st/d3_D5.4_M57_N4x28+64_1.3_0.0045_n1.npz
{
date -u +%H:%M:%S
$W solve $Z 5.4 73:4x28+56:1.3:0.0045 73:4x28+64:1.3:0.0045 65:4x28+64:1.3:0.0045 --out=st/d3 --tol=1e-10
date -u +%H:%M:%S
echo "exit $?"
} > logs/b24.log 2>&1
