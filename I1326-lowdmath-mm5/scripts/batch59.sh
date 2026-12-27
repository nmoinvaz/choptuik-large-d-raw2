#!/bin/bash
gtail --pid=77216 -f /dev/null
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool7/log_chain.py solve st/s7_D14.75_M73_J1500_a0.06.txt 14.75"
date -u "+%F %H:%M"; $C 73:3x28+56:1.3:auto --exact --it=20 --show --out=st/x7; echo "exact: exit $?"
date -u "+%F %H:%M"; $C 73:3x28+56:1.3:auto --exact --mutate=round --it=20 --show --out=st/c7; echo "round: exit $?"
date -u "+%F %H:%M"; $C 73:3x28+32:1.3:auto --fine --it=20 --show --out=st/h7; echo "h 0.047: exit $?"
date -u "+%F %H:%M"
