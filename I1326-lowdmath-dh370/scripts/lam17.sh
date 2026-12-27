#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8
timeout 1500 nice -n 10 ~/Source/venv-1326k/bin/python tool4/lam2.py st/n4_D7.5_M57_N132_1.3_0.0108_n1.npz 25 132 80 44+72 3x20+60 > logs/lam17.log 2>&1; echo exit >> logs/lam17.log
