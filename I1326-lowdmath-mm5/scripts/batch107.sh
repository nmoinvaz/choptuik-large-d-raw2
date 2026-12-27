#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4; C="/opt/homebrew/bin/gtimeout 9000 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
$C tool17/log_inputs.py step st/x9_D19_M89_N3x40+70*.npz st/x7_D14.25_M89_N4x39+72*.npz st/x7_D14.75_M81_N3x32+64*.npz st/r6_D9.4_M97_N28*.npz st/x7_D1[5-9]_*.npz --out=st/step.jsonl; echo "exit $?"
