#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python
timeout 2400 nice -n 10 $PY tool2/log_colloc.py solve st/w4_D7.5_M41_N80_1.3_0.0108_1.npz 7.5 41:80:1.2:0.0108 41:96:1.2:0.0108 41:112:1.2:0.0108 41:112:1.35:0.0108 49:112:1.2:0.0108 57:112:1.2:0.0108 65:112:1.2:0.0108 73:112:1.2:0.0108 73:124:1.2:0.0108 --out=st/n4 > logs/n75.log 2>&1
echo "exit $?" >> logs/n75.log
