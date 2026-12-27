#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 3600 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool11/log_chain.py"
r() { date -u "+%F %H:%M:%S"; $C solve "$@" --exact --it=20 --show; echo "$*: exit $?"; }
gtail --pid=14412 -f /dev/null; r $(ls st/s10_D21*.txt) 21 89:3x36+64:1.3:auto --out=st/x10
r st/s9_D19.txt 19 81:3x28+56:1.3:auto --out=st/z9
r $(ls st/s11_D25*.txt) 25 89:3x36+56:1.3:auto --out=st/x11
r st/s8_D19_M73_J1120_a0.0509.txt 19 73:3x36+64:1.3:auto 81:3x36+64:1.3:auto --out=st/x8
date -u "+%F %H:%M:%S"
