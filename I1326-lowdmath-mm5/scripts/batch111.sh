#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
/opt/homebrew/bin/gtail --pid=$1 -f /dev/null
for f in st/w41.npz st/w10_qd.npz; do $C tool18/log_inputs.py solver $f; echo "$f: exit $?"; $C tool18/log_inputs.py solver $f --mutate=double; echo "$f double: exit $?"; done
