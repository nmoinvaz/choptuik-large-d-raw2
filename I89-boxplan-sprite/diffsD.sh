#!/bin/bash
# first and second differences of X'(e) M(e) and of X' V_N in e at D = 100, 125, 150, 175, block J 60 M 21 on a centre J 60 M 25
cd ~/wfarbox/solver/inner_conv; B=$HOME/outfarbox/dif; mkdir -p $B
for D in 100 125 150 175; do S=$HOME/outfarbox/states/m33_$D.npz; [ $D = 100 ] && S=$HOME/outfarbox/states/m33_d100.npz
  ( ulimit -v 3500000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py near $S --M=25 --J=60 --h=1e-9,1e-7,1e-5 --prefix=$B/d$D >> $HOME/outfarbox/logs/dif_$D.log 2>&1
    nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py diffs --states=$B/d${D}_c.npz,$B/d${D}_p1e-09.npz,$B/d${D}_m1e-09.npz,$B/d${D}_p1e-07.npz,$B/d${D}_m1e-07.npz,$B/d${D}_p1e-05.npz,$B/d${D}_m1e-05.npz --J=60 --M=21 --M2=29 --Lm=29 --N1=66 --out=$HOME/outfarbox/logs/diffs.jsonl >> $HOME/outfarbox/logs/dif_$D.log 2>&1 )
done
