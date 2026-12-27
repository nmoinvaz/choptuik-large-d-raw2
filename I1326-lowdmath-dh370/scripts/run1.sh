#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4; PY=~/Source/venv-1326k/bin/python
for a in "56 1.5" "64 1.5" "64 3"; do set -- $a; nice $PY log_colloc.py solve st/s4_D12_M41_J600.txt 12 41 $1 $2 --u0=0.08 --it=4 --full --out=st/c12_M41_N$1_$2.npz > logs/c12_M41_N$1_$2.log 2>&1; done; echo END >> logs/run1.log
