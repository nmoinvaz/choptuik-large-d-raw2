#!/bin/bash
gtail --pid=97184 -f /dev/null
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool9/log_chain.py"
date -u "+%F %H:%M:%S"; $C solve st/x7_D14.75_M73_N3x32+64_1.3_*_n1.npz 14.75 81:3x32+64:1.3:auto --exact --it=20 --show --out=st/x7; echo "7 at M 81: exit $?"
date -u "+%F %H:%M:%S"; $C walk st/r6 9.4 st/r6.jsonl,$(ls st/r6_D1[1234]_*.npz | paste -sd, -) --exact --harm=14 --fill=1.4 --show; echo "6 at D 9.4: exit $?"
date -u "+%F %H:%M:%S"
