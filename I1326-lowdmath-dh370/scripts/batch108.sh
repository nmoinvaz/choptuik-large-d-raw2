#!/bin/bash
cd ~/Source/out-1326math/recipe; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
timeout 7000 nice -n 10 venv/bin/python -u ../tool17/log_inputs.py step st/x8_D18.3_M97_N2x42+76*.npz st/x8_D19_M81_N3x40+68*.npz st/x8_D2[0-3]_*.npz st/m6_*.npz st/r6_D9.7_M89*.npz st/r6_D10.5_M81*.npz st/r6_D11_*.npz --out=st/step.jsonl > ../logs/b108.log 2>&1; echo "exit $?" >> ../logs/b108.log
