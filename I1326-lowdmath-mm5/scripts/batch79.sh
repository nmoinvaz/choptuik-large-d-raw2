#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool13/log_chain.py"
date -u "+%F %H:%M:%S"; $C walk st/x7 14.25 st/x7.jsonl --exact --harm=15 --cone=64 --show; echo "7 at D 14.25: exit $?"
date -u "+%F %H:%M:%S"
