#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; PY=~/Source/venv-1326k/bin/python; W="timeout 2400 nice -n 10 $PY tool4/log_chain.py"; Z=st/s6_D11_M73_J2930_a0.075.txt
{
wait-arriba log --pattern '^exit' --existing --timeout 10m logs/b30.log
date -u +%H:%M:%S
$W solve $Z 11 73:3x32+64:1.3:0.0291:n1:0.4 --out=st/f6 --tol=1e-12 --it=10 --show --fine
date -u +%H:%M:%S
$W solve $Z 11 73:3x32+80:1.3:0.0291:n1:0.4 --out=st/f6 --tol=1e-12 --it=1 --show --fine
date -u +%H:%M:%S
echo "exit $?"
} > logs/b32.log 2>&1
