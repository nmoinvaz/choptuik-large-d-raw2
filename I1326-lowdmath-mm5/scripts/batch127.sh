#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
date -u +%H:%M:%S; $C tool19/log_inputs.py step st/x9_D19_M89_N3x40+70*.npz $(ls st/r6_D9.4_M97_N28*.npz) st/x7_D14.25_M89_N4x39+72*.npz st/x7_D14.75_M81_N3x32+64*.npz --out=st/step19.jsonl; echo "steps: exit $?"
date -u +%H:%M:%S; $C tool19/log_inputs.py solver st/f11_D25_M105_N2x50+82*.npz; echo "solver 11: exit $?"
date -u +%H:%M:%S
