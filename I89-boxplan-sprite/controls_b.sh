#!/bin/bash
# controls: the small box again (exit 0), then with X' of one term (exit 1) and with a one-term centre (exit 1); N 13 as in the run
cd ~/wfarbox/solver/inner_conv; EA=$(python3 -c "print(1/150.5)"); EB=$(python3 -c "print(1/145.5)"); rm -rf $HOME/outfarbox/ctl_b1 $HOME/outfarbox/ctl_b2 $HOME/outfarbox/ctl_b3; mkdir -p $HOME/outfarbox/ctl_b1 $HOME/outfarbox/ctl_b2 $HOME/outfarbox/ctl_b3
A="box --ea=$EA --eb=$EB --J=75 --M=17 --Jc=75 --Mc=21 --M2q=130 --cap=0.19 --d2=0.094 --start=$HOME/outfarbox/states/m33_150.npz --held= --N=13 --Ks=5,6"
case $1 in
 ok) ( ulimit -v 4500000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py $A --tmp=$HOME/outfarbox/ctl_b1 > $HOME/outfarbox/logs/ctl_box.log 2>&1; echo "rc $?" >> $HOME/outfarbox/logs/ctl_box.log );;
 mut) ( ulimit -v 4500000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py $A --mutate=inverse0 --tmp=$HOME/outfarbox/ctl_b2 > $HOME/outfarbox/logs/ctl_box_inverse0.log 2>&1; echo "rc $?" >> $HOME/outfarbox/logs/ctl_box_inverse0.log
   nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py $A --mutate=center --tmp=$HOME/outfarbox/ctl_b3 > $HOME/outfarbox/logs/ctl_box_center.log 2>&1; echo "rc $?" >> $HOME/outfarbox/logs/ctl_box_center.log );;
esac
