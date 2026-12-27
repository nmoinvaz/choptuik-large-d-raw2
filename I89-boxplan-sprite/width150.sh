#!/bin/bash
# step 3 (i): widest box with one X' and a centre linear in e, at D 150, block J 75 M 17 on a centre J 75 M 21; x'' = 690 (the 4-piece pieces: 675 to 706)
cd ~/wfarbox/solver/inner_conv; mkdir -p $HOME/outfarbox/w150
( ulimit -v 3500000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py width --D=150 --w0=1e-11 --steps=13 --J=75 --M=17 --Jc=75 --Mc=21 --M2q=130 --cap=0.19 --d2=0.094 --xpp=690 --held= --start=$HOME/outfarbox/states/m33_150.npz --tmp=$HOME/outfarbox/w150 --out=$HOME/outfarbox/logs/width150.jsonl > $HOME/outfarbox/logs/width150.log 2>&1 )
