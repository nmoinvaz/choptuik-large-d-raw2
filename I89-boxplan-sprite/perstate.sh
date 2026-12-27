#!/bin/bash
cd ~/wfarbox/solver/inner_conv
for D in 150 175 130 115; do ( ulimit -v 3500000; nice -n 10 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 ~/venv/bin/python far_box_plan.py perstate $HOME/outfarbox/states/m33_$D.npz --nu1=91,161 --out=$HOME/outfarbox/logs/perstate.jsonl >> $HOME/outfarbox/logs/perstate_$D.log 2>&1 ); done
