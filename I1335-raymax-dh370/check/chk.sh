#!/bin/bash
cd ~/Source/out-raymax-rev; export OPENBLAS_NUM_THREADS=1; R=~/Source/out-raymax; P="nice -n 10 $HOME/Source/venv-1326k/bin/python -B turns_collapse_check.py $R/bg $(ls $HOME/Source/out-raymax/r3/echo_B_*.csv | tr '\n' ' ')"
$P --out=turns_collapse_check.csv > chk.log 2>&1; echo "plain rc $?" > chk.rc; $P --mutate=at > chk_mut.log 2>&1; echo "at rc $?" >> chk.rc; date -u +%H:%M > endchk
