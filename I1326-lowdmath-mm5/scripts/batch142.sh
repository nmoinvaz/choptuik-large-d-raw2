#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=3 OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
/opt/homebrew/bin/gtail -n +1 -F logs/b139.log 2>/dev/null | grep -m1 "11 at D 25: exit"
date -u +%H:%M:%S; $C tool20/log_chain.py solve $(ls st/x9_D19_M89_N3x40+70*.npz) 19 89:3x40+70:1.3:0.104 --exact --it=20 --show --out=st/c9; echo "9 at D 19 a: exit $?"
date -u +%H:%M:%S; $C tool20/log_chain.py solve $(ls st/c9_D19_M89_N3x40+70*.npz) 19 97:3x40+70:1.3:0.104 97:3x44+78:1.3:0.104 --exact --it=20 --show --out=st/c9; echo "9 at D 19 b: exit $?"
date -u +%H:%M:%S; $C tool20/log_chain.py solve $(ls st/q10_D21_M105_N2x50+78*.npz) 21 105:2x50+78:1.6:0.121:n1:0.2 113:2x50+78:1.6:0.121:n1:0.2 113:2x56+86:1.6:0.121:n1:0.2 --exact --it=20 --show --out=st/c10; echo "10 at D 21: exit $?"
date -u +%H:%M:%S; $C tool20/log_inputs.py back $(ls st/c9_D19_M97_N3x44+78*.npz) --off=1e-5 --points=st/returns20.jsonl; echo "back 9: exit $?"
date -u +%H:%M:%S; $C tool20/log_inputs.py back $(ls st/c10_D21_M113_N2x56+86*.npz) --off=1e-5 --points=st/returns20.jsonl; echo "back 10: exit $?"
date -u +%H:%M:%S
