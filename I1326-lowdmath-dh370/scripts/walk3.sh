#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4; PY=~/Source/venv-1326k/bin/python; T=st/w3_D
timeout 9000 nice -n 10 $PY tool/log_colloc.py walk st/w3 6,5.4,4.85,4.5,4.34,4.16,4,3.85,3.7,3.55,3.4,3.3,3.2,3.12,3.067,3.037 st/s3_D12_M33_N52_1.3_0.09_1.npz,st/s3_D10_M33_N56_1.3_0.06_1.npz,st/s3_D8.8_M33_N60_1.3_0.045_1.npz,${T}8.142_M33_N60_1.3_0.0296_1.npz,${T}7.6_M41_N72_1.3_0.0215_1.npz,${T}7.111_M41_N72_1.3_0.0155_1.npz,${T}6.7_M49_N84_1.3_0.0112_1.npz 49 92 --aim=1e-6 --dN=16 >> logs/walk3.log 2>&1
echo "exit $?" >> logs/walk3.log
