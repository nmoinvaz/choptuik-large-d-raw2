#!/bin/bash
# solution 6 by the recipe: D 10 with more harmonics, D 10.5 between, then small steps down
cd ~/Source/out-1326math/recipe; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; CHAIN="timeout 5400 nice -n 10 venv/bin/python lowd/solver/inner_conv/log_chain.py"; K=$(ls st/r6_D1[01234]_*.npz | paste -sd,)
{
date -u +%H:%M:%S
$CHAIN solve st/r6_D10_M65_N4x28+60_1.3_0.0191_n1.npz 10 81:4x28+60:1.3:auto --fine --it=20 --show --out=st/r6; echo "D 10, M 81: exit $?"
date -u +%H:%M:%S
$CHAIN walk st/r6 10.5 $K --fine --tries=0 --harm=14 --fill=1.4 --show; echo "D 10.5: exit $?"
date -u +%H:%M:%S
$CHAIN walk st/r6 9.7 st/r6.jsonl,$(ls st/r6_D1[1234]_*.npz | paste -sd,) --fine --tries=0 --harm=14 --fill=1.4 --show; echo "D 9.7: exit $?"
date -u +%H:%M:%S
$CHAIN walk st/r6 9.4 st/r6.jsonl,$(ls st/r6_D1[1234]_*.npz | paste -sd,) --fine --harm=14 --fill=1.4 --show; echo "D 9.4: exit $?"
date -u +%H:%M:%S
} > ../logs/b55.log 2>&1
