#!/bin/bash
cd ~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
EA=$(python3 -c "print(1/101)"); EB=$(python3 -c "print(1/98)")
OUT=$HOME/Source/out-i89box/partB/box100n
mkdir -p $OUT/nodes
timeout 3500 nice -n 10 ~/Source/venv-1326n/bin/python far_box_close.py box --ea=$EA --eb=$EB --N=13 --Nsim=41 --Ks=5,6,7 --J=90 --M=29 --Jc=90 --Mc=33 --M2q=158 --cap=0.19 --d2=0.094 --Bg=1e9 --controls=0 --start=$HOME/Source/choptuik-large-d-raw2/I89-d100-block/mm5/c90_73r_90_100.npz --tmp=$OUT/nodes --out=$OUT/box100n.jsonl > $OUT/box100n.log 2>&1
echo "rc=$? $(date -u +%H:%M)" >> $OUT/rc.txt
