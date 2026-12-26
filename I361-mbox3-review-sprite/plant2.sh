#!/bin/bash
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; B=~/inmb3; O=~/outmbox3rev/plant; f=$B/lines/b1/mm5_b1_m01_4.jsonl
L=$(ls $B/lines/b1/*.jsonl | grep -v p15 | tr '\n' ' '); LL=$(echo $L | sed "s#$f##")
for t in b2one wronghash1 bigr oddmeta; do
  if [ $t = b2one ]; then X=$L; else X=$LL; fi
  echo "path with plant $t"; nice -n 10 $P mode_box2_check.py path $B/center/f2b1.npz $X $O/$t.jsonl --re=-0.1 --code=c69e7c2db6dc | grep -v "^Re" | cut -c1-200; echo "rc=${PIPESTATUS[0]}"
done
echo "path, every file but one with the wrong hash"
nice -n 10 $P mode_box2_check.py path $B/center/f2b1.npz $(ls $O/wh_*.jsonl | grep -v mm5_b1_m01_4) $f --re=-0.1 --code=c69e7c2db6dc | grep -v "^Re"; echo "rc=${PIPESTATUS[0]}"
