#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 3600 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool15/log_chain.py"
r() { date -u "+%F %H:%M:%S"; $C solve "$@" --exact --it=20 --show; echo "$*: exit $?"; }
r st/s11_D25_M89_J1380_a0.0392.txt 25 89:2x44+68:1.6:auto:n1:0.2 97:2x44+68:1.6:auto:n1:0.2 97:2x50+78:1.6:auto:n1:0.2 --out=st/q11
