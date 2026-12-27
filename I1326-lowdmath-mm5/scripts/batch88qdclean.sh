#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
P=$HOME/Source/venv-1326k/bin/python; $P tool15/mkstart.py tool15 21 89:3x44+68:1.3:0.121 st/s10_D21_M89_J1520_a0.048.txt st/w10_qdclean.npz && $C tool15/log_inputs.py solver st/w10_qdclean.npz; echo "exit $?"
