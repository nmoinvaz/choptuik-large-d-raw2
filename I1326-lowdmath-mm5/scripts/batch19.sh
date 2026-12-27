#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; W="timeout 1500 nice -n 10 $PY tool4/log_chain.py"; Z=$(ls st/c4_D7.5_M41_N132*.npz)
{
for n in 4x20+32:1.3:0.0108:n1:0.6 4x20+44:1.3:0.0108:n1:0.4 4x16+48:1.3:0.0108:n1:0.3 4x16+56:1.3:0.0108:n1:0.2 3x16+56:1.3:0.0108:n1:0.2 6x12+48:1.3:0.0108:n1:0.3 6x16+48:1.3:0.0108:n1:0.3 5x20+44:1.3:0.0108:n1:0.4 3x24+44:1.3:0.0108:n1:0.4; do $W solve $Z 7.5 41:$n --out=st/d4 --tol=1e-10 | grep -v blocks | sed "s/^D/$n D/"; done
$PY tool4/prof2.py $Z 7.5 41 6x16+40 6x16+48:0.3
echo "exit $?"
} > logs/b19.log 2>&1
