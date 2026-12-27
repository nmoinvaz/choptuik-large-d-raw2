#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python; T="timeout 1500 nice -n 10 $PY"
O=st/s4_D8_M73_N120_1.5_0.0148.npz; [ -f $O ] || O=st/out8_M49_N120_1.5_0.0148.npz
for b in 0.1 0.03 0.3 1; do $T log_colloc.py solve $O 8 57:88:1.3:0.0148:$b 57:104:1.3:0.0148:$b --out=st/b8 > logs/bend8_$b.log 2>&1; done
echo END >> logs/batch2.log
