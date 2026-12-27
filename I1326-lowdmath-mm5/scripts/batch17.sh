#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; W="timeout 1500 nice -n 10 $PY tool4/log_chain.py"; Z=st/n4_D7.5_M57_N132_1.3_0.0108_n1.npz
wait-arriba proc 'tool3/log_colloc.py solve st/n4_D7.5' --timeout 10m > /dev/null 2>&1
{
date -u; /usr/bin/time -l $W compare $Z 7.5 57:4x16+60:1.3:0.0108
for n in 132 3x20+60 2x32+60 6x16+60 96+36 8x16+60; do $W solve $Z 7.5 41:$n:1.3:0.0108 --out=st/c4 --tol=1e-10 | grep -v blocks; done
echo "exit $?"
} > logs/b17.log 2>&1
