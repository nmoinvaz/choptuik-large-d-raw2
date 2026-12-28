#!/bin/bash
cd ~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
EA=$(python3 -c "print(1/150.5)"); EB=$(python3 -c "print(1/145.5)")
OUT=$HOME/Source/out-i89box/partB/box150g
mkdir -p $OUT/nodes
timeout 3300 nice -n 10 ~/Source/venv-1326n/bin/python far_box_close.py box --ea=$EA --eb=$EB --N=13 --Ks=4,5,6,7 --J=75 --M=17 --Jc=75 --Mc=21 --M2q=130 --cap=0.19 --d2=0.094 --Bg=1e9 --controls=1 --start=$HOME/Source/out-i89box/states/m33_150.npz --tmp=$OUT/nodes --out=$OUT/box150g.jsonl > $OUT/box150g.log 2>&1
echo "rc=$? $(date -u +%H:%M)" >> $OUT/rc.txt
