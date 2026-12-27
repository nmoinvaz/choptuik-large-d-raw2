#!/bin/bash
# usage: mutbox.sh MUTATION KS
cd ~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
EA=$(python3 -c "print(1/150.5)"); EB=$(python3 -c "print(1/145.5)")
OUT=$HOME/Source/out-i89box/step4
mkdir -p $OUT/nodes_$1
timeout 3300 nice -n 10 ~/Source/venv-1326n/bin/python far_box_close.py box --mutate=$1 --ea=$EA --eb=$EB --N=13 --Ks=$2 --J=75 --M=17 --Jc=75 --Mc=21 --M2q=130 --cap=0.19 --d2=0.094 --start=$HOME/Source/out-i89box/states/m33_150.npz --tmp=$OUT/nodes_$1 > $OUT/box150_$1.log 2>&1
echo "$1 rc=$? $(date -u +%H:%M)" >> $OUT/box150_mut_rc.txt
