#!/bin/bash
# validation of the node rule N = ceil(pi (K - 1) / (2 arccos(1/1.1))): the upper half of the range, D 127.1 to 175, block J 60 M 21 (the D 130 row of section 1), N 30
cd ~/wfarbox/solver/inner_conv; mkdir -p $HOME/outfarbox/val2
EA=$(python3 -c "print(1/173)"); EB=$(python3 -c "print(1/(127.1218-2))")
( ulimit -v 5200000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py box --ea=$EA --eb=$EB --N=30 --Ks=8,9,10,11 --J=60 --M=21 --Jc=60 --Mc=25 --M2q=144 --cap=0.19 --d2=0.085 --start=$HOME/outfarbox/states/m33_150.npz --held=-0.83,0.37 --tmp=$HOME/outfarbox/val2 --out=$HOME/outfarbox/logs/val2.jsonl > $HOME/outfarbox/logs/val2.log 2>&1; echo "rc $?" >> $HOME/outfarbox/logs/val2.log )
