#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; W="timeout 1500 nice -n 10 $PY tool4/log_chain.py"; Z=st/n4_D7.5_M57_N132_1.3_0.0108_n1.npz
{
for n in 3x28+52:1.3:0.0108 4x28+40:1.3:0.0108:n1:0.6 4x28+36:1.3:0.0108:n1:0.6 4x28+32:1.2:0.0108:n1:0.7 3x28+40:1.2:0.0108:n1:0.5; do date -u +%H:%M:%S; $W solve $Z 7.5 57:$n --out=st/d4 --tol=1e-10; done
echo "exit $?"
} > logs/b22.log 2>&1
