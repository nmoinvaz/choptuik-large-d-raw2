#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool10/log_chain.py"
cp st/x7_D14.75_M81_N3x32+64_1.3_*_n1.npz st/x7_D14.75_M73_N3x32+64_1.3_*_n1.npz st/keep7/
for D in 15 16 17 18 19; do f=$(ls st/s7_D${D}_M*.txt); M=${f##*_M}; M=${M%.txt}; date -u "+%F %H:%M:%S"; $C solve $f $D $M:3x32+64:1.3:auto --exact --it=20 --show --out=st/x7; echo "7 at D $D: exit $?"; done
date -u "+%F %H:%M:%S"; $C walk st/x7 14.25 st/x7.jsonl --exact --harm=15 --fill=1.6 --show; echo "7 at D 14.25: exit $?"
date -u "+%F %H:%M:%S"
