#!/bin/bash
cd ~/Source/out-1326math/recipe
export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6; C="timeout 5400 nice -n 10 venv/bin/python -u ../tool19"
{
tail -n +1 -F ../logs/b120.log 2>/dev/null | grep -m1 "solver 8 D 19: exit"
date -u +%H:%M:%S; venv/bin/python ../tool19/log_inputs.py tails --brief --runs=st/x8.jsonl --out=st/ratio.jsonl st/x8_D17.6*.npz
date -u +%H:%M:%S; $C/log_inputs.py step st/x8_D18.3_M97_N2x42*.npz st/x8_D19_M81_N3x40*.npz --out=st/step19.jsonl; echo "steps: exit $?"
date -u +%H:%M:%S
} > ../logs/b132.log 2>&1
