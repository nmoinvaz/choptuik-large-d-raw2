#!/bin/bash
# step 6: the whole test on a box of D 147.5 to 152.5 (N 13 nodes), block J 75 M 17, centre J 75 M 21, bQ at M2 130 (strip 0.19), D2 at nu1 132
cd ~/wfarbox/solver/inner_conv; mkdir -p $HOME/outfarbox/b150
EA=$(python3 -c "print(1/150.5)"); EB=$(python3 -c "print(1/145.5)")
( ulimit -v 4500000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py box --ea=$EA --eb=$EB --N=13 --Ks=3,4,5,6,7 --J=75 --M=17 --Jc=75 --Mc=21 --M2q=130 --cap=0.19 --d2=0.094 --start=$HOME/outfarbox/states/m33_150.npz --tmp=$HOME/outfarbox/b150 --out=$HOME/outfarbox/logs/box150.jsonl > $HOME/outfarbox/logs/box150.log 2>&1 )
