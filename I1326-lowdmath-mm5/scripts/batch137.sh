#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
date -u +%H:%M:%S; $C tool19/log_inputs.py step $(ls st/x9_D20_M89_N3x44+78*.npz) $(ls st/x9_D20_M89_N3x40+70*.npz) --out=st/step19.jsonl; echo "steps 9: exit $?"
date -u +%H:%M:%S
