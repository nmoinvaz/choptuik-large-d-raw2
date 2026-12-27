#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 3600 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool13/log_chain.py"
r() { date -u "+%F %H:%M:%S"; $C solve "$@" --exact --it=3 --show; echo "$*: exit $?"; }
X=$(ls st/x10_D21_M89_N3x44+68*.npz)
r $X 21 89:3x44+80:1.3:0.129 --out=st/z10a
r $X 21 89:3x52+68:1.3:0.129 --out=st/z10b
