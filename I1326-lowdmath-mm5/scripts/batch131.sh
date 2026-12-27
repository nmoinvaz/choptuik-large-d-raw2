#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
/opt/homebrew/bin/gtail -n +1 -F logs/b129.log 2>/dev/null | grep -m1 "steps 10, 11: exit"
P=$HOME/Source/venv-1326k/bin/python; f=$(ls st/r6_D9.4_M97_N28*.npz | head -1); set -- $($P gam.py $f); date -u +%H:%M:%S; $C tool19/log_chain.py solve $1 $2 $3 --exact --gam=1.01 --it=20 --show --out=st/map6; echo "gam 6 at D $2: exit $?"
date -u +%H:%M:%S; $C tool19/log_chain.py solve st/s9_D20_M81_J1380_a0.0499.txt 20 81:3x40+70:1.3:auto --exact --it=20 --show --out=st/x9; echo "9 at D 20: exit $?"
date -u +%H:%M:%S
