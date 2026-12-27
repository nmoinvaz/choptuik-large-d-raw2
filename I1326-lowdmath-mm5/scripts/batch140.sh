#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=3 OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
/opt/homebrew/bin/gtail -n +1 -F logs/b138.log 2>/dev/null | grep -m1 "9 at D 20: exit"
date -u +%H:%M:%S; $C tool20/log_inputs.py step st8/x8_D17.6_M97_N3x39*.npz st8/x8_D18.3_M97_N2x42*.npz st8/x8_D19_M81_N3x40*.npz st/x7_D12.7_M97_N5x39*.npz st/x7_D12.2_M97_N5x39*.npz $(ls st/r6_D9.4_M97_N28*.npz) --out=st/step20.jsonl; echo "steps: exit $?"
date -u +%H:%M:%S
