#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
/opt/homebrew/bin/gtail -n +1 -F logs/b134.log 2>/dev/null | grep -m1 "9 at D 21: exit"
date -u +%H:%M:%S; $C tool19/log_chain.py solve $(ls st/x9_D21_M89_N3x40+70*.npz) 21 89:3x44+78:1.3:auto --exact --it=20 --show --out=st/x9; echo "9 at D 21, points: exit $?"
date -u +%H:%M:%S
