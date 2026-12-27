#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; W="timeout 1500 nice -n 10 $PY tool4/log_chain.py"; Z=$(ls st/c4_D7.5_M41_N132*.npz)
{
for n in 4x16+44:1.3:0.0108:n1:0.4/0 4x16+44:1.3:0.0108:n1:0.4/2 4x16+44:1.3:0.0108:n1:0.4/5 5x16+44:1.3:0.0108:n1:0.4/2 6x16+44:1.3:0.0108:n1:0.4/2 6x16+44:1.3:0.0108:n1:0.4/5 6x12+44:1.3:0.0108:n1:0.4/2 4x20+44:1.3:0.0108:n1:0.4/2 3x24+36:1.3:0.0108:n1:0.4/2 3x24+40:1.3:0.0108:n1:0.4/1 ; do $W solve $Z 7.5 41:$n --out=st/d4 --tol=1e-10 | grep -v blocks | sed "s|^D|$n D|"; done
echo "exit $?"
} > logs/b20.log 2>&1
