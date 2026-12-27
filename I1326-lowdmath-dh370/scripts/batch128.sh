#!/bin/bash
cd ~/Source/out-1326math/recipe
export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6; C="timeout 5400 nice -n 10 venv/bin/python -u ../tool19"
{
tail -n +1 -F ../logs/b126.log 2>/dev/null | grep -m1 "gam 6 at D .*exit"
date -u +%H:%M:%S; $C/log_inputs.py step st/x8_D18.3_M97_N2x42*.npz st/x8_D19_M81_N3x40*.npz --out=st/step19.jsonl; echo "steps: exit $?"
date -u +%H:%M:%S
} > ../logs/b128.log 2>&1
