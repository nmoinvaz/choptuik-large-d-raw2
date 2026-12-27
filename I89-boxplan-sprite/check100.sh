#!/bin/bash
cd ~/wfarbox/solver/inner_conv; B=$HOME/ind100/dh610/blk_full3.json; S=$HOME/outfarbox/states/t100_73_90_100.npz
( ulimit -v 4000000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py check100 $B $S --out=$HOME/outfarbox/logs/check100.jsonl > $HOME/outfarbox/logs/check100.log 2>&1; echo "rc $?" >> $HOME/outfarbox/logs/check100.log
  nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py check100 $B $S --mutate=noweight --out=$HOME/outfarbox/logs/check100.jsonl > $HOME/outfarbox/logs/check100_mut.log 2>&1; echo "rc $?" >> $HOME/outfarbox/logs/check100_mut.log )
