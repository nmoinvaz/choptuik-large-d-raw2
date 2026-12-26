#!/bin/bash
# path_run.sh BOX RE: mode_box2_check.py path on one line and its mutations
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; B=~/inmb3; box=$1; re=$2
if [ $re = 1.5 ]; then L=$(ls $B/lines/$box/*p15*.jsonl | tr '\n' ' '); else L=$(ls $B/lines/$box/*.jsonl | grep -v p15 | tr '\n' ' '); fi
for m in "" hash box bigr code drop short; do a=""; [ -n "$m" ] && a="--mutate=$m"; echo "== path $box $re $a"; nice -n 10 $P mode_box2_check.py path $B/center/f2$box.npz $L --re=$re --code=c69e7c2db6dc $a 2>&1 | cut -c1-400; echo "rc=${PIPESTATUS[0]}"; done
