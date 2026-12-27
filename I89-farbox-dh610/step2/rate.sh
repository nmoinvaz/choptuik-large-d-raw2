#!/bin/bash
cd ~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
for T in 1 2 4; do
  OPENBLAS_NUM_THREADS=$T OMP_NUM_THREADS=$T timeout 1500 nice -n 10 ~/Source/venv-1326n/bin/python far_box_rate.py >> ~/Source/out-i89box/step2/rate.jsonl 2>> ~/Source/out-i89box/step2/rate.err
  echo "T=$T rc=$? $(date -u +%H:%M)" >> ~/Source/out-i89box/step2/rate_rc.txt
done
echo done >> ~/Source/out-i89box/step2/rate_rc.txt
