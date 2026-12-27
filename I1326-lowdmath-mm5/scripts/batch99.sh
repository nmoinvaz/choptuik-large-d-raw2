#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
$C why2.py st/w41.npz; $C why3.py st/w10_qd.npz 0.1; echo "exit $?"
