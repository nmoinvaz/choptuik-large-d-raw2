#!/bin/bash
cd ~/Source/out-1326math/recipe; export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6; CHAIN="timeout 5400 nice -n 10 venv/bin/python -u ../tool13/log_chain.py"
{
for D in 19 20 21 22 23; do f=$(ls st/s8_D${D}_*.txt); M=${f#*_M}; M=${M%%_*}; S="$M:3x36+64:1.3:auto"; [ $D = 19 ] && S="$S 81:3x36+64:1.3:auto 81:3x40+68:1.3:auto"
date -u +%H:%M:%S; $CHAIN solve $f $D $S --exact --it=20 --show --out=st/x8; echo "8 at D $D: exit $?"; done
date -u +%H:%M:%S; $CHAIN walk st/x8 18.3 st/x8.jsonl --exact --harm=20 --cone=64 --show; echo "8 at D 18.3: exit $?"
date -u +%H:%M:%S
} > ../logs/b81.log 2>&1
