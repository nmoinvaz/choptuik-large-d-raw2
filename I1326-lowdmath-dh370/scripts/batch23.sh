#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; PY=~/Source/venv-1326k/bin/python; W="timeout 1800 nice -n 10 $PY tool4/log_chain.py"
{
date -u +%H:%M:%S
$W solve st/n3_D6_M57_N124_1.3_0.00552_n1.npz 6 57:4x24+52:1.3:0.00552 57:4x28+52:1.3:0.00552 --out=st/d3 --tol=1e-10
date -u +%H:%M:%S
$W solve st/n3_D5.4_M57_N140_1.3_0.0045_n1.npz 5.4 57:4x24+56:1.3:0.0045 57:4x28+56:1.3:0.0045 57:4x28+64:1.3:0.0045 --out=st/d3 --tol=1e-10
date -u +%H:%M:%S
echo "exit $?"
} > logs/b23.log 2>&1
