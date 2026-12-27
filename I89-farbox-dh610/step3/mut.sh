#!/bin/bash
cd ~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=$HOME/Source/choptuik-large-d-raw2/I89-boxplan-sprite/perstate.jsonl; O=$HOME/Source/out-i89box/step3; : > $O/rc.txt
for m in base e omega norm fields tables d2flip; do
  if [ $m = base ]; then a=""; else a="--mutate=$m"; fi
  timeout 600 nice -n 10 ~/Source/venv-1326n/bin/python far_box_once.py check --perstate=$P $a > $O/check_$m.log 2>&1
  echo "$m rc=$?" >> $O/rc.txt
done
