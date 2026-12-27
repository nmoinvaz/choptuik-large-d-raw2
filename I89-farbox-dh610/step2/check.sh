#!/bin/bash
cd ~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
F=$HOME/Source/choptuik-large-d-raw2/I89-farblock-sprite/f70.pkl
O=$HOME/Source/out-i89box/step2
for m in base nobound nopad nokernel; do
  a=""; [ $m != base ] && a="--mutate=$m"
  timeout 900 nice -n 10 ~/Source/venv-1326n/bin/python far_box_fft.py check --fields=$F $a > $O/check_$m.log 2>&1
  echo "$m rc=$?" >> $O/check_rc.txt
done
echo done >> $O/check_rc.txt
