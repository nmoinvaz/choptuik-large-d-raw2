#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=3 OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
/opt/homebrew/bin/gtail -n +1 -F logs/b143.log 2>/dev/null | grep -m1 "11 at D 25, steps: exit"
date -u +%H:%M:%S; $C tool20/log_inputs.py back $(ls st/c9_D19_M97_N3x44+78*.npz) --off=1e-5 --points=st/returns20.jsonl; echo "back 9: exit $?"
date -u +%H:%M:%S
