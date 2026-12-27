#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 3600 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool15/log_chain.py"
r() { date -u "+%F %H:%M:%S"; $C solve "$@" --exact --it=20 --show; echo "$*: exit $?"; }
r st/s10_D21_M89_J1520_a0.048.txt 21 89:3x44+68:1.3:auto 97:3x44+68:1.3:auto 97:3x48+76:1.3:auto --out=st/q10
