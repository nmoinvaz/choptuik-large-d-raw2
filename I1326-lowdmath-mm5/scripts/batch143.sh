#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=3 OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
/opt/homebrew/bin/gtail -n +1 -F logs/b140.log 2>/dev/null | grep -m1 "steps: exit"
date -u +%H:%M:%S; $C tool20/log_chain.py solve $(ls st/c11_D25_M105_N2x50+82*.npz) 25 105:2x50+94:1.6:0.177:n1:0.2 105:2x50+104:1.6:0.177:n1:0.2 113:2x50+104:1.6:0.177:n1:0.2 --exact --it=20 --show --out=st/c11; echo "11 at D 25, steps: exit $?"
date -u +%H:%M:%S
