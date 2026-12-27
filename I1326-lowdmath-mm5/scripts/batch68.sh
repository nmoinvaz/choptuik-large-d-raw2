#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 3600 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool10/log_chain.py"
r() { date -u "+%F %H:%M:%S"; $C solve "$@" --exact --it=20 --show; echo "$*: exit $?"; }
r st/s9_D19.txt 19 81:3x28+56:1.3:auto --out=st/x9
r $(ls st/s10_D21*.txt) 21 89:3x28+60:1.3:auto --out=st/x10
r $(ls st/s11_D25*.txt) 25 89:3x28+64:1.3:auto --out=st/x11
r st/x8_D19_M73_N3x28+56_1.3_*_n1.npz 19 81:3x28+56:1.3:auto 81:3x32+64:1.3:auto --out=st/x8
date -u "+%F %H:%M:%S"
