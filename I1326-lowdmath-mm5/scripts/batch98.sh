#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 3600 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool16/log_chain.py"
r() { date -u "+%F %H:%M:%S"; $C solve "$@" --exact --it=20 --show; echo "$*: exit $?"; }
r st/q10_D21_M97_N2x50+78_1.6_0.121_n1.npz 21 105:2x50+78:1.6:0.121:n1:0.2 105:2x56+86:1.6:0.121:n1:0.2 --out=st/q10
