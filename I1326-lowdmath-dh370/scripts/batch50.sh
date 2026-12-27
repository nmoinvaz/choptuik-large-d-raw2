#!/bin/bash
# solution 6, the recipe of LOW_D_MATH.md from a clean clone: the seed at D 10, D 11 from D 12, 13, 14, then the walk
cd ~/Source/out-1326math; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; W="timeout 5400 nice -n 10 $HOME/Source/venv-1326k/bin/python clean/solver/inner_conv/log_chain.py"
{
date -u +%H:%M:%S
$W solve st/s6_D10_M65_J4100_a0.075.txt 10 65:4x28+60:1.3:auto --out=st/r6 --it=20 --show --fine; echo "seed at D 10: exit $?"
date -u +%H:%M:%S
$W solve st/f6_D12_M65_N3x32+64_1.3_0.0427_n1.npz,$(ls st/f6_D13_*.npz | head -1),$(ls st/f6_D14_*.npz | head -1) 11 73:4x28+60:1.3:auto --out=st/o6 --it=20 --show --fine; echo "D 11 from 12, 13, 14: exit $?"
date -u +%H:%M:%S
} > logs/b50.log 2>&1
