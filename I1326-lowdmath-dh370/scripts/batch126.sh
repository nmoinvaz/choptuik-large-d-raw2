#!/bin/bash
cd ~/Source/out-1326math/recipe
export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6; C="timeout 5400 nice -n 10 venv/bin/python -u ../tool19"
{
tail -n +1 -F ../logs/b120.log 2>/dev/null | grep -m1 "solver 8 D 19: exit"
date -u +%H:%M:%S; venv/bin/python ../tool19/log_inputs.py tails --brief --runs=st/x8.jsonl,st/m6.jsonl,st/r6.jsonl --out=st/ratio.jsonl st/x8_D1*.npz st/m6_D1*.npz st/r6*.npz
f=$(ls st/r6_D9.4_M97_N28*.npz | head -1); set -- $(venv/bin/python ../gam.py $f); date -u +%H:%M:%S; $C/log_chain.py solve $1 $2 $3 --exact --gam=1.01 --it=20 --show --out=st/map6; echo "gam 6 at D $2: exit $?"
date -u +%H:%M:%S
} > ../logs/b126.log 2>&1
