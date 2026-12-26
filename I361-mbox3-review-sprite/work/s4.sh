#!/bin/bash
# s4.sh BOX J: mode_box.py sides, the run's code and main's, both lines
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; B=~/inmb3; box=$1; J=$2
export OPENBLAS_NUM_THREADS=1
for code in ~/outmbox3rev/work/runcode/mode_box.py ~/wmbox3rev/solver/inner_conv/mode_box.py; do for re in -0.1 1.5; do
  echo "== $code sides $box J $J re $re ($(date -u +%H:%M:%S)) sha $(sha256sum $code | cut -c1-12)"; nice -n 10 $P $code sides $B/center/f2$box.npz $J 31 --re=$re; echo "rc=$?"
done; done
