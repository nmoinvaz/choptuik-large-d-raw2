#!/bin/bash
cd ~/wfarbox/solver/inner_conv; B=$HOME/outfarbox/dif
for D in 100 125; do
  nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py diffs --states=$B/d${D}_c.npz,$B/d${D}_p1e-09.npz,$B/d${D}_m1e-09.npz,$B/d${D}_p1e-07.npz,$B/d${D}_m1e-07.npz,$B/d${D}_p1e-05.npz,$B/d${D}_m1e-05.npz --J=60 --M=21 --M2=29 --Lm=29 --N1=66 --out=$HOME/outfarbox/logs/diffs2.jsonl >> $HOME/outfarbox/logs/dif2_$D.log 2>&1
done
