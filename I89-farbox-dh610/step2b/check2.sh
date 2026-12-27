#!/bin/bash
cd ~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
timeout 1500 nice -n 10 ~/Source/venv-1326n/bin/python far_box_fft.py check --fields=$HOME/Source/out-farblock/f90r.pkl > ~/Source/out-i89box/step2b/check_own.log 2>&1
echo "base rc=$?" >> ~/Source/out-i89box/step2b/mut_rc.txt
for m in twist nobound nopad nokernel; do
  timeout 1500 nice -n 10 ~/Source/venv-1326n/bin/python far_box_fft.py check --fields=$HOME/Source/out-farblock/f90r.pkl --mutate=$m > ~/Source/out-i89box/step2b/mut_$m.log 2>&1
  echo "$m rc=$?" >> ~/Source/out-i89box/step2b/mut_rc.txt
done
