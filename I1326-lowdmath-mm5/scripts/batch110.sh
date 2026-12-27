#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool18"
/opt/homebrew/bin/gtail --pid=$1 -f /dev/null
r() { f=$(ls $1); k=$2; D=$3; shift 3; date -u +%H:%M:%S; $C/log_chain.py solve $f $D "$@" --exact --it=20 --show --out=st/$k; echo "$k at D $D: exit $?"; }
$C/log_inputs.py back st/x9_D19_M89_N3x40+70*.npz --off=1e-5 --points=st/returns.jsonl; echo "back 9: exit $?"
for D in 15 16 17 18 19; do r "st/x7_D${D}_M*.npz" f7 $D 81:3x32+64:1.3:auto 81:3x36+72:1.3:auto; done
date -u +%H:%M:%S
