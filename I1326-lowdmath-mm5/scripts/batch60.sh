#!/bin/bash
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2
date -u "+%F %H:%M"; /opt/homebrew/bin/gtimeout 3600 nice -n 10 ~/Source/venv-1326k/bin/python -u tool8/log_chain.py solve st/s6_D12.txt 12 65:3x32+64:1.3:auto --exact --it=20 --show --tol=1e-24 --out=st/x6; echo "exit $?"; date -u "+%F %H:%M"
