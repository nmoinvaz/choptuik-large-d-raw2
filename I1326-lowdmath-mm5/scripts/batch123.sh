#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
for s in 57:2x50+82:1.6:0.177:n1:0.2 57:2x44+68:1.6:0.177:n1:0.2 57:2x50+100:1.6:0.177:n1:0.2 57:2x50+82:1.3:0.177:n1:0.2 57:2x50+82:2.0:0.177:n1:0.2 57:1x60+82:1.6:0.177:n1:0.1 57:3x44+68:1.3:0.177:n1:0.4; do
date -u +%H:%M:%S; $C tool18/log_chain.py solve st/s11_D25_M89_J1380_a0.0392.txt 25 $s --exact --it=12 --show --out=st/g11; echo "11 at D 25, $s: exit $?"; done
date -u +%H:%M:%S
