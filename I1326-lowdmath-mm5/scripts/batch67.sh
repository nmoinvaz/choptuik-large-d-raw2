#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 3600 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool10/log_chain.py"
r() { date -u "+%F %H:%M:%S"; $C solve "$@" --exact --it=20 --show; echo "$*: exit $?"; }
r st/s6_D12.txt 12 65:3x32+64:1.3:auto --mutate=entry --out=st/e6
r st/s6_D12.txt 12 65:3x32+52:1.3:auto --mutate=entry --out=st/e6
r st/s6_D12.txt 12 65:3x32+52:1.3:auto --out=st/y6
r st/s6_D12.txt 12 73:3x32+64:1.3:auto --mutate=entry --out=st/e6
date -u "+%F %H:%M:%S"
