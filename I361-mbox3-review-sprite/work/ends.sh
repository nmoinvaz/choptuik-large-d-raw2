#!/bin/bash
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; W=~/outmbox3rev/work; B=~/inmb3; box=$1; lo=$2; hi=$3; re=$4; shift 4
S=$W/sel_${box}_$re.jsonl; n=$(wc -l < $S)
for e in "$@"; do echo "== norms $box $re at e=$e"; nice -n 10 $P mode_box2_check.py review norms $B/center/poly_$box.json $S --box=$lo,$hi --J=30 --points=$n --e=$e 2>&1 | grep -v "^review" | awk '{print $1,$2,$3,$4,$5,$6,$7,$8,$9,$10}' | tail -12; done
