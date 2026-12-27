#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
/opt/homebrew/bin/gtail -n +1 -F logs/b127.log 2>/dev/null | grep -m1 "solver 11: exit"
date -u +%H:%M:%S; $C tool19/log_inputs.py step st/q10_D21_M105_N2x50+78*.npz st/f11_D25_M105_N2x50+82*.npz st/q10_D21_M105_N2x56+86*.npz --out=st/step19.jsonl; echo "steps 10, 11: exit $?"
date -u +%H:%M:%S
