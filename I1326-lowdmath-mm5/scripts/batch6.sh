#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6 VECLIB_MAXIMUM_THREADS=6; PY=~/Source/venv-1326k/bin/python
timeout 900 nice -n 10 $PY log_colloc.py solve st/s4_D9_M57_J2000.txt 9 49:80:1.3:0.0254:1 --out=st/b9 > logs/m9.log 2>&1
timeout 900 nice -n 10 $PY log_colloc.py solve st/s4_D8.5_M57_J2800.txt 8.5 49:80:1.3:0.0198:1 57:80:1.3:0.0198:1 57:92:1.3:0.0198:1 --out=st/b85 > logs/m85.log 2>&1
timeout 9000 nice -n 10 $PY log_colloc.py walk st/w4 7.5,7,6.5,6,5.5,5 st/b12_D12_M57_N76_1.3_0.08_1.npz,st/b10_D10_M57_N84_1.3_0.0411_1.npz,st/b8_D8_M73_N100_1.3_0.0148_1.npz,st/b9_D9_M49_N80_1.3_0.0254_1.npz,st/b85_D8.5_M57_N92_1.3_0.0198_1.npz 65 104 --show > logs/walk4.log 2>&1
echo "exit $?" >> logs/walk4.log
