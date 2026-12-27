#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; PY=~/Source/venv-1326k/bin/python; T="timeout 2400 nice -n 10 $PY tool3/log_colloc.py"
{
$T solve st/s5_D10_M65_J3230.txt 10 65:112:1.3:auto --show --out=st/g5
$T solve st/s5_D10.5_M57_J2640.txt 10.5 57:104:1.3:auto --out=st/g5
$T solve st/s5_D11_M57_J2070.txt 11 57:104:1.3:auto --out=st/g5
echo "exit $?"
} > logs/b15.log 2>&1
