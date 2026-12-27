#!/bin/bash
# solution 6: the M step and a second layout at D 11, then D 13 and D 14, then D 11 from D 12, 13, 14
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; PY=~/Source/venv-1326k/bin/python; W="timeout 3600 nice -n 10 $PY tool4/log_chain.py"
{
date -u +%H:%M:%S
$W solve st/f6_D11_M73_N3x32+64_1.3_0.0291_n1.npz 11 81:3x32+64:1.3:0.0291:n1:0.4 81:4x28+52:1.3:0.0291:n1:0.5 --out=st/f6 --tol=1e-10 --it=10 --show --fine; echo "steps at D 11: exit $?"
date -u +%H:%M:%S
$W solve st/s6_D13_M65_J1490_a0.075.txt 13 65:3x32+56:1.3:auto:n1:0.4 --out=st/f6 --tol=1e-10 --it=12 --show --fine; echo "D 13: exit $?"
$W solve st/s6_D14_M65_J1090_a0.069.txt 14 65:3x32+56:1.3:auto:n1:0.4 --out=st/f6 --tol=1e-10 --it=12 --show --fine; echo "D 14: exit $?"
date -u +%H:%M:%S
$W walk st/p6 11 $(ls st/f6_D1[234]_*.npz | paste -sd,) --fine --show --harm=13.8 --fill=1.4 --tol=1e-10; echo "walk to D 11: exit $?"
date -u +%H:%M:%S
} > logs/b40.log 2>&1
