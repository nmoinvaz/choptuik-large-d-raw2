#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; PY=~/Source/venv-1326k/bin/python; W="timeout 2400 nice -n 10 $PY tool4/log_chain.py"; Z=st/g5_D10_M65_N112_1.3_0.0276_n1.npz
{
date -u +%H:%M:%S
for n in 57:3x28+52:1.3:0.0276:n1:0.4 57:3x28+44:1.2:0.0276:n1:0.7 57:3x28+60:1.3:0.0276:n1:0.4 65:3x28+52:1.3:0.0276:n1:0.4 73:3x28+60:1.3:0.0276:n1:0.4; do $W solve $Z 10 $n --out=st/f5 --tol=1e-12 --it=6 --show --fine; done
date -u +%H:%M:%S
echo "exit $?"
} > logs/b30.log 2>&1
