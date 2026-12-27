#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool9/log_chain.py solve"; S7="st/s7_D14.75_M73_J1500_a0.06.txt"
date -u "+%F %H:%M:%S"; $C $S7 14.75 73:3x28+56:1.3:auto --exact --it=20 --show --out=st/x7; echo "exact: exit $?"
date -u "+%F %H:%M:%S"; $C $S7 14.75 73:3x28+56:1.3:auto --exact --mutate=round --it=8 --show --out=st/c7; echo "round: exit $?"
date -u "+%F %H:%M:%S"; $C st/x7_D14.75_M73_N3x28+56_1.3_*_n1.npz 14.75 81:3x28+56:1.3:auto 73:3x32+64:1.3:auto --exact --it=20 --show --out=st/x7; echo "M and layout steps: exit $?"
date -u "+%F %H:%M:%S"; $C st/s8_D19_M73_J1120_a0.0509.txt 19 73:3x28+56:1.3:auto --exact --it=20 --show --out=st/x8; echo "solution 8: exit $?"
date -u "+%F %H:%M:%S"
