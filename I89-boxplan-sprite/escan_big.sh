#!/bin/bash
# robustness of the degree for a <= 0.05: one piece [1/173, 1/98] with the larger block J 60 M 21 on a centre J 60 M 25
cd ~/wfarbox/solver/inner_conv; E0=$(python3 -c "print(1/173)"); E1=$(python3 -c "print(1/98)")
( ulimit -v 4500000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py escan --ea=$E0 --eb=$E1 --N=17 --J=60 --M=21 --Jc=60 --Mc=25 --start=$HOME/outfarbox/states/m33_d100.npz --tmp=$HOME/outfarbox/esc_big --out=$HOME/outfarbox/logs/escan_big.jsonl --held=-0.83,-0.37,0.37,0.83 > $HOME/outfarbox/logs/escan_big.log 2>&1 )
