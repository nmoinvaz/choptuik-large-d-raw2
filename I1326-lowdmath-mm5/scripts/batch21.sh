#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; W="timeout 1500 nice -n 10 $PY tool4/log_chain.py"; Z=st/n4_D7.5_M57_N132_1.3_0.0108_n1.npz
{
date -u; $W compare $Z 7.5 57:3x24+44:1.3:0.0108
for n in 3x24+44 3x24+52 4x24+44 3x28+48 3x32+44 3x24+48:1.3:0.0108:n1:0.3; do case $n in *:*) v=$n;; *) v=$n:1.3:0.0108;; esac; date -u +%H:%M:%S; $W solve $Z 7.5 57:$v --out=st/d4 --tol=1e-10; done
echo "exit $?"
} > logs/b21.log 2>&1
