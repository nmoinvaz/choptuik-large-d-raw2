#!/bin/bash
until test -e ~/Source/out-1326math/GO; do read -t 20 < <(tail -f /dev/null); done
cd ~/Source/out-1326math/recipe; export RAYON_NUM_THREADS=8 OMP_NUM_THREADS=8 OPENBLAS_NUM_THREADS=8; CHAIN="timeout 3600 nice -n 10 ../venv-native/bin/python lowd/solver/inner_conv/log_chain.py"
{
for j in "10 89:4x28+60 st/r6_D10_M81_N4x28+60_1.3_0.0191_n1.npz" "14 73:3x32+56 st/r6_D14_M65_N3x32+56_1.3_0.0721_n1.npz" "13 73:3x32+56 st/r6_D13_M65_N3x32+56_1.3_0.0557_n1.npz" "12 73:3x32+64 st/r6_D12_M65_N3x32+64_1.3_0.0414_n1.npz"; do set -- $j
date -u +%H:%M:%S; $CHAIN solve $3 $1 $2:1.3:auto --fine --it=20 --show --out=st/m6; echo "D $1, $2: exit $?"; done
date -u +%H:%M:%S
} > ../logs/b58.log 2>&1
