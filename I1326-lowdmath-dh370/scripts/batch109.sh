#!/bin/bash
cd ~/Source/out-1326math/recipe; tail --pid=$1 -f /dev/null
export PYTHONPATH=~/Source/md-107a-site RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6; C="timeout 5400 nice -n 10 venv/bin/python -u ../tool18"
{
r() { f=$(ls $1); k=$2; D=$3; shift 3; date -u +%H:%M:%S; $C/log_chain.py solve $f $D "$@" --exact --it=20 --show --out=st/$k; echo "$k at D $D: exit $?"; }
r "st/m6_D12_M73*.npz" f6 12 81:3x32+64:1.3:auto 81:3x36+72:1.3:auto
r "st/x8_D20_M73*.npz" f8 20 81:3x36+64:1.3:auto 81:3x40+68:1.3:auto
r "st/m6_D13_M73*.npz" f6 13 81:3x32+56:1.3:auto 81:3x36+64:1.3:auto
r "st/m6_D14_M73*.npz" f6 14 81:3x32+56:1.3:auto 81:3x36+64:1.3:auto
r "st/x8_D21_M73*.npz" f8 21 81:3x36+64:1.3:auto 81:3x40+68:1.3:auto
r "st/x8_D22_M73*.npz" f8 22 81:3x36+64:1.3:auto 81:3x40+68:1.3:auto
r "st/x8_D23_M65*.npz" f8 23 73:3x36+64:1.3:auto 73:3x40+68:1.3:auto
r "st/m6_D10_M89*.npz" f6 10 97:4x28+60:1.3:auto 97:4x31+66:1.3:auto
date -u +%H:%M:%S
} > ../logs/b109.log 2>&1
