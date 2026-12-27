#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; PY=~/Source/venv-1326k/bin/python; W="timeout 3600 nice -n 10 $PY tool4/log_chain.py"
{
date -u +%H:%M:%S
$W solve st/s6_D12_M65_J2090_a0.075.txt 12 65:3x32+64:1.3:auto:n1:0.4 --out=st/f6 --tol=1e-10 --it=10 --show --fine
$W solve st/s6_D13_M65_J1490_a0.075.txt 13 57:3x32+64:1.3:auto:n1:0.4 --out=st/f6 --tol=1e-10 --it=10 --show --fine
$W solve st/s6_D14_M65_J1090_a0.069.txt 14 57:3x32+64:1.3:auto:n1:0.4 --out=st/f6 --tol=1e-10 --it=10 --show --fine
date -u +%H:%M:%S
$W walk st/p6 11 $(ls st/f6_D1[234]_*.npz | paste -sd,) --fine --show --harm=11 --fill=1.4 --tol=1e-10
date -u +%H:%M:%S
echo "exit $?"
} > logs/b34.log 2>&1
