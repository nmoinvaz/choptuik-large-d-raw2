#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
X=$(ls st/q10_D21_M105_N2x50+78*.npz)
$C tool17/log_inputs.py back $X --off=1e-5 --save --points=st/tests.jsonl; echo "back 10: exit $?"
$C tool17/log_inputs.py solver $X --points=st/tests.jsonl; echo "solver 10: exit $?"
