#!/bin/bash
cd ~/Source/out-1326math/recipe; tail -n +1 -F ../logs/b112.log 2>/dev/null | grep -m1 "back 8 D 18.3: exit"; systemctl --user stop math-ret
export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6; C="timeout 5400 nice -n 10 venv/bin/python -u ../tool18"
K=$(ls st/x8_D18.3_M89_N2x39*.npz st/x8_D19_M81_N3x40*.npz st/x8_D2[0-3]_*.npz | tr "\n" ","); K=${K%,}
{
date -u +%H:%M:%S; $C/log_chain.py walk st/x8 17.6 $K --exact --harm=23 --cone=64 --show; echo "8 at D 17.6: exit $?"
f=$(ls -t st/x8_D17.6_*.npz | head -1); date -u +%H:%M:%S; [ -n "$f" ] && $C/log_inputs.py back $f --off=1e-5 --points=st/returns.jsonl; echo "back 8 D 17.6: exit $?"
date -u +%H:%M:%S; $C/log_inputs.py solver st/x8_D19_M81_N3x40+68*.npz --points=st/returns.jsonl; echo "solver 8 D 19: exit $?"
date -u +%H:%M:%S
} > ../logs/b120.log 2>&1
