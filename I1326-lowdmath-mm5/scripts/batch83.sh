#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=2 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u"
X9=$(ls st/x9_D19_M81_N3x36+64*.npz)
date -u "+%F %H:%M:%S"; $C tool14/log_inputs.py solver $X9; echo "solver s9: exit $?"
date -u "+%F %H:%M:%S"; $C tool14/log_inputs.py solver $X9 --mutate=blind; echo "solver s9 blind: exit $?"
date -u "+%F %H:%M:%S"; $C tool14/log_inputs.py back $X9 --off=1e-5; echo "back s9: exit $?"
date -u "+%F %H:%M:%S"; $C tool14/log_chain.py solve $X9 19 89:3x36+64:1.3:0.104 89:3x40+70:1.3:0.104 --exact --it=20 --show --out=st/x9; echo "9 steps: exit $?"
date -u "+%F %H:%M:%S"; $C tool14/log_inputs.py plant $(ls st/x6_D12_M65_N3x32+64*.npz); echo "plant s6: exit $?"
date -u "+%F %H:%M:%S"
$C tool14/log_inputs.py back $(ls st/x7_D14.25_M89_N4x39+72*.npz) --off=1e-5; echo "back s7: exit $?"; date -u "+%F %H:%M:%S"
