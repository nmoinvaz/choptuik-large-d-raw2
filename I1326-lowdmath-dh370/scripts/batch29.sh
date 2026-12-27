#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; PY=~/Source/venv-1326k/bin/python; W="timeout 2400 nice -n 10 $PY tool4/log_chain.py"; Z=st/g5_D10_M65_N112_1.3_0.0276_n1.npz
{
for n in 57:3x24+44 57:3x28+52 57:3x28+60 65:3x28+52; do $W solve $Z 10 $n:1.3:0.0276:n1:0.4 --out=st/q5 --tol=2e-8 --it=5; done
echo "exit $?"
} > logs/b29.log 2>&1
