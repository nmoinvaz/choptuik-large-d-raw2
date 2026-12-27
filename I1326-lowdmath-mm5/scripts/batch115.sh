#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
/opt/homebrew/bin/gtail --pid=$1 -f /dev/null
t() { date -u +%H:%M:%S; $C tool18/log_inputs.py "$@"; echo "$*: exit $?"; }
t solver $(ls st/x9_D19_M89_N3x40+70*.npz) --points=st/returns.jsonl
t solver st/w41.npz; t solver st/w41.npz --mutate=double; t solver st/w10_qd.npz --mutate=double
t step $(ls st/q10_D21_M105_N2x56+86*.npz) --out=st/step.jsonl
date -u +%H:%M:%S; $C tool18/log_chain.py solve st/s11_D25_M89_J1380_a0.0392.txt 25 105:2x50+82:1.6:0.177:n1:0.2 113:2x50+82:1.6:0.177:n1:0.2 113:2x56+90:1.6:0.177:n1:0.2 --exact --it=20 --show --out=st/f11; echo "11 at D 25: exit $?"
t back $(ls -t st/f11_D25*.npz | head -1) --off=1e-5 --points=st/returns.jsonl
date -u +%H:%M:%S
