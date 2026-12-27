#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool18"
date -u +%H:%M:%S; $C/log_inputs.py back st/x9_D19_M89_N3x40+70*.npz --off=1e-5 --points=st/returns.jsonl; echo "back 9: exit $?"
/opt/homebrew/bin/gtail --pid=$1 -f /dev/null
date -u +%H:%M:%S; $C/log_chain.py solve st/m6_D10_M89_N4x28+60*.npz 10 97:4x28+60:1.3:auto 97:4x31+66:1.3:auto --exact --it=20 --show --out=st/f6; echo "6 at D 10: exit $?"
date -u +%H:%M:%S; $C/log_inputs.py step st/q10_D21_M105_N2x50+78*.npz --out=st/step.jsonl; echo "step 10: exit $?"
date -u +%H:%M:%S; $C/log_chain.py walk st/x7 13.2 st/x7.jsonl --exact --harm=15 --cone=64 --show; echo "7 at D 13.2: exit $?"
date -u +%H:%M:%S
