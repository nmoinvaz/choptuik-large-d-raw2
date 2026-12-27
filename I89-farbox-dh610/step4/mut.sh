#!/bin/bash
cd ~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
: > ~/Source/out-i89box/step4/mut_rc.txt
for m in norm nob nod noc nofactor nofz; do
  timeout 900 nice -n 10 ~/Source/venv-1326n/bin/python far_box_close.py check --mutate=$m > ~/Source/out-i89box/step4/mut_$m.log 2>&1
  echo "$m rc=$?" >> ~/Source/out-i89box/step4/mut_rc.txt
done
