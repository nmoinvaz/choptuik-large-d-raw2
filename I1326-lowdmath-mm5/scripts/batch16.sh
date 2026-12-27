#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; W="timeout 1500 nice -n 10 $PY tool3/log_colloc.py solve"; Z=st/n4_D7.5_M57_N132_1.3_0.0108_n1.npz
{
$W $Z 7.5 57:160:1.3:0.0108 --out=st/e4 --tol=1e-10
for n in 28+72 44+72 60+60 44+52; do $W $Z 7.5 57:$n:1.3:0.0108 --out=st/e4 --tol=1e-10; done
echo "exit $?"
} > logs/b16.log 2>&1
