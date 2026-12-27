#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=3 OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
p=94504
/opt/homebrew/bin/gtail -n +1 -F logs/b142.log 2>/dev/null | grep -m1 "10 at D 21: exit"
kill $p; for q in $(ps -Ao pid,command | grep "log_input[s].py back st/c9_D19" | awk "{print \$1}"); do kill $q; done
date -u +%H:%M:%S; $C tool20/log_inputs.py back $(ls st/c10_D21_M113_N2x56+86*.npz) --off=1e-5 --points=st/returns20.jsonl; echo "back 10: exit $?"
date -u +%H:%M:%S
