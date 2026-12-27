#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; PY=~/Source/venv-1326k/bin/python; W="timeout 2400 nice -n 10 $PY tool4/log_chain.py"; Z=st/g5_D10_M65_N112_1.3_0.0276_n1.npz
{
date -u +%H:%M:%S
$W solve $Z 10 57:3x24+36:1.2:0.0276:n1:0.7 57:3x28+36:1.2:0.0276:n1:0.7 57:3x28+44:1.2:0.0276:n1:0.7 57:4x28+44:1.2:0.0276:n1:0.7 65:3x28+44:1.2:0.0276:n1:0.7 65:3x28+36:1.2:0.0276:n1:0.7 --out=st/q5 --tol=1e-10 --show
date -u +%H:%M:%S
echo "exit $?"
} > logs/b27.log 2>&1
