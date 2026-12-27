#!/bin/bash
cd ~/Source/out-1326math/recipe; [ -n "$1" ] && [ "$1" != 0 ] && tail --pid=$1 -f /dev/null
export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6; C="timeout 5400 nice -n 10 venv/bin/python -u ../tool18"
{
r() { f=$(ls $1); k=$2; D=$3; shift 3; date -u +%H:%M:%S; $C/log_chain.py solve $f $D "$@" --exact --it=20 --show --out=st/$k; echo "$k at D $D: exit $?"; }
date -u +%H:%M:%S; $C/log_inputs.py back st/x8_D19_M81_N3x40+68*.npz --off=1e-5 --points=st/returns.jsonl; echo "back 8 D 19: exit $?"
date -u +%H:%M:%S; $C/log_inputs.py back st/x8_D18.3_M97_N2x42+76*.npz --off=1e-5 --points=st/returns.jsonl; echo "back 8 D 18.3: exit $?"
r "st/m6_D10_M89*.npz" f6 10 97:4x28+60:1.3:auto 97:4x31+66:1.3:auto
date -u +%H:%M:%S; $C/log_chain.py walk st/x8 17.6 st/x8.jsonl --exact --harm=23 --cone=64 --show; echo "8 at D 17.6: exit $?"
date -u +%H:%M:%S
} > ../logs/b112.log 2>&1
