#!/bin/bash
# the small box of section 5 again with the final code: N 13, K 3 to 7, four held-out points
cd ~/wfarbox/solver/inner_conv; mkdir -p $HOME/outfarbox/b150b
EA=$(python3 -c "print(1/150.5)"); EB=$(python3 -c "print(1/145.5)")
( ulimit -v 5200000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py box --ea=$EA --eb=$EB --N=13 --Ks=3,4,5,6,7 --J=75 --M=17 --Jc=75 --Mc=21 --M2q=130 --cap=0.19 --d2=0.094 --start=$HOME/outfarbox/states/m33_150.npz --tmp=$HOME/outfarbox/b150b --out=$HOME/outfarbox/logs/box150b.jsonl > $HOME/outfarbox/logs/box150b.log 2>&1; echo "rc $?" >> $HOME/outfarbox/logs/box150b.log )
