#!/bin/bash
# controls: width ladder (unmutated tail steps, then --mutate=center)
cd ~/wfarbox/solver/inner_conv; mkdir -p $HOME/outfarbox/ctl_w1 $HOME/outfarbox/ctl_w2
A="width --D=150 --J=75 --M=17 --Jc=75 --Mc=21 --M2q=130 --cap=0.19 --d2=0.094 --xpp=690 --held= --start=$HOME/outfarbox/states/m33_150.npz"
( ulimit -v 3500000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py $A --w0=3.2e-10 --steps=3 --tmp=$HOME/outfarbox/ctl_w1 > $HOME/outfarbox/logs/ctl_width.log 2>&1; echo "rc $?" >> $HOME/outfarbox/logs/ctl_width.log
  nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py $A --w0=1e-11 --steps=3 --mutate=center --tmp=$HOME/outfarbox/ctl_w2 > $HOME/outfarbox/logs/ctl_width_center.log 2>&1; echo "rc $?" >> $HOME/outfarbox/logs/ctl_width_center.log )
