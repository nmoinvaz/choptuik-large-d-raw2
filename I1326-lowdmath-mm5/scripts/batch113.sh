#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool18"
date -u +%H:%M:%S; $C/log_inputs.py back st/x9_D19_M89_N3x40+70*.npz --off=1e-5 --points=st/returns.jsonl; echo "back 9: exit $?"
date -u +%H:%M:%S; $C/log_chain.py walk st/x7 13.7 st/x7.jsonl --exact --harm=15 --cone=64 --show; echo "7 at D 13.7: exit $?"
date -u +%H:%M:%S; $C/log_inputs.py back $(ls -t st/x7_D13.7_*.npz | head -1) --off=1e-5 --points=st/returns.jsonl; echo "back 7: exit $?"
date -u +%H:%M:%S
