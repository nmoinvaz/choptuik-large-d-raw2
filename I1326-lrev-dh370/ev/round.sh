#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PATH=$HOME/.local/bin:$PATH CTL_LOG=/home/nathan/Source/out-lrev/ev/controls2.txt
R="nice -n 10 /home/nathan/Source/venv-1326k/bin/python solver/rt/l_review.py"; X="--exist2 /home/nathan/Source/out-lrev/data/I1326-exist2 --ichi /home/nathan/Source/out-lrev/data/I1326-lcert-dh370/r4/ichi_float.npy"
for g in 261 260 146; do /home/nathan/Source/out-lrev/ctl.sh $R round $X --group $g --per 80 --every 40; done
