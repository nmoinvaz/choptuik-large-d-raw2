#!/bin/bash
cd ~/Source/out-1326math; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4; C="/opt/homebrew/bin/gtimeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python -u tool18"
/opt/homebrew/bin/gtail --pid=$1 -f /dev/null
date -u +%H:%M:%S; $C/log_chain.py solve st/m6_D10_M89_N4x28+60*.npz 10 97:4x28+60:1.3:auto 97:4x31+66:1.3:auto --exact --it=20 --show --out=st/f6; echo "6 at D 10: exit $?"
date -u +%H:%M:%S; $C/log_inputs.py step st/q10_D21_M105_N2x50+78*.npz --out=st/step.jsonl; echo "step 10: exit $?"
A=$(ls st/x7_D14.25_M81_*.npz st/x7_D14.75_M73_N3x32*.npz st/x7_D15_*.npz st/x7_D16_*.npz st/x7_D17_*.npz | tr "\n" ","); L=$(ls st/x7_D13.7_M89_*.npz)
for D in 13.2 12.7 12.2 11.75; do
date -u +%H:%M:%S; $C/log_chain.py walk st/x7 $D $L,${A%,} --exact --harm=15 --cone=64 --show || { echo "7 at D $D: exit $?"; break; }
echo "7 at D $D: exit 0"; L=$(ls st/x7_D${D}_M89_*.npz | head -1),$L
done
date -u +%H:%M:%S
