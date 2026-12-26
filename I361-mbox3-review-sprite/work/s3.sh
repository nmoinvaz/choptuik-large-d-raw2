#!/bin/bash
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; W=~/outmbox3rev/work; B=~/inmb3
box=$1; lo=$2; hi=$3
R=$(ls $B/lines/$box/*.jsonl | tr '\n' ' ')
run(){ echo "== $*"; nice -n 10 "$@"; echo "rc=$?"; }
run $P mode_box2_check.py poly $W/box2p.poly.json $B/center/poly_$box.json 1/2000 13/10000 $lo $hi --rcert=1.31e-14 --rfields=2e-14
for m in shift drop bigr; do run $P mode_box2_check.py poly $W/box2p.poly.json $B/center/poly_$box.json 1/2000 13/10000 $lo $hi --rcert=1.31e-14 --rfields=2e-14 --mutate=$m | tail -3; done
run $P mode_box2_check.py fields $B/center/f2$box.npz $B/center/poly_$box.json $lo $hi
run $P mode_box2_check.py fields $B/center/f2$box.npz $B/center/poly_$box.json $lo $hi --mutate=shift | tail -2
