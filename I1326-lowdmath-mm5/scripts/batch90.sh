#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; P="/opt/homebrew/bin/gtimeout 1500 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
D=$1; F=$2; T=$3; shift 3
for s in "$@"; do date -u "+%H:%M:%S"; $P tool15/mkstart.py tool15 $D $s $F st/w_$T.npz && $P tool15/log_inputs.py solver st/w_$T.npz; echo "$s: exit $?"; done
