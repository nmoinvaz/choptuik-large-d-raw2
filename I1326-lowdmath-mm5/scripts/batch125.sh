#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
/opt/homebrew/bin/gtail --pid=46474  -f /dev/null
P=$HOME/Source/venv-1326k/bin/python; date -u +%H:%M:%S; $P tool19/log_inputs.py tails --brief --runs=st/x7.jsonl,st/x9.jsonl,st/q10.jsonl,st/f11.jsonl,st/f6.jsonl,st/r6.jsonl --out=st/ratio.jsonl st/x7_D1*.npz st/x9_D*.npz st/q10_D21*.npz st/f11*.npz st/f6*.npz st/r6*.npz st/p4*.npz
f=$(ls -t st/x7_D12.7_M97_*.npz | head -1); set -- $($P gam.py $f); date -u +%H:%M:%S; $C tool19/log_chain.py solve $1 $2 $3 --exact --gam=1.01 --it=20 --show --out=st/map7; echo "gam 7 at D $2: exit $?"
A=$(ls st/x7_D12.7_M89_*.npz st/x7_D13.2_M89_*.npz st/x7_D13.7_M89_*.npz st/x7_D14.25_M81_*.npz st/x7_D15_*.npz st/x7_D16_*.npz st/x7_D17_*.npz | tr "\n" ",")
date -u +%H:%M:%S; $C tool19/log_chain.py walk st/x7 12.2 ${A%,} --exact --harm=15 --cone=64 --show; echo "7 at D 12.2: exit $?"
date -u +%H:%M:%S
