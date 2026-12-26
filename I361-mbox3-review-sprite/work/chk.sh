#!/bin/bash
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; B=~/inmb3; export OPENBLAS_NUM_THREADS=1
for box in b1 b2; do for m in "" energy half; do a=""; [ -n "$m" ] && a="--mutate=$m"
 echo "== mode_box.py check $box $a ($(date -u +%H:%M:%S))"; nice -n 10 $P ~/outmbox3rev/work/runcode/mode_box.py check $B/center/f2$box.npz 30 17 $a 2>&1 | tail -4 | cut -c1-200; echo "rc=${PIPESTATUS[0]}"; done; done
echo done
