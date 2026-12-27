#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; W="timeout 1500 nice -n 10 $PY tool4/log_chain.py"; Z=$(ls st/c4_D7.5_M41_N132*.npz)
{
for n in 44+72 60+60 2x32+60 4x20+60 4x16+60 6x16+60 8x16+60 8x12+60 4x20+48 4x20+40 4x20+48:1.3:0.0108:n1:0.7; do case $n in *:*) v=$n;; *) v=$n:1.3:0.0108;; esac; $W solve $Z 7.5 41:$v --out=st/d4 --tol=1e-10 | grep -v blocks; done
echo "exit $?"
} > logs/b18.log 2>&1
