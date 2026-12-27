#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=3 OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
date -u +%H:%M:%S; $C tool20/log_chain.py solve $(ls st/x9_D20_M89_N3x44+78*.npz) 20 89:3x44+78:1.3:0.122 89:3x40+70:1.3:0.122 --exact --it=20 --show --out=st/c9; echo "9 at D 20: exit $?"
date -u +%H:%M:%S
