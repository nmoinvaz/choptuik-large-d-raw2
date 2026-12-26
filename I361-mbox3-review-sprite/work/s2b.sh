#!/bin/bash
# s2.sh BOX LO HI EMID: the reviewer's back, node, norms for one box
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; W=~/outmbox3rev/work; B=~/inmb3
box=$1; lo=$2; hi=$3; em=$4; poly=$B/center/poly_$box.json
export OPENBLAS_NUM_THREADS=1
run(){ echo "== $* ($(date -u +%H:%M:%S))"; nice -n 10 "$@"; echo "rc=$?"; }
run $P mode_box2_check.py review back $poly --box=$lo,$hi
run $P mode_box2_check.py review back $poly --box=$lo,$hi --mutate=box
run $P mode_box2_check.py review node $poly --box=$lo,$hi
run $P mode_box2_check.py review node $poly --box=$lo,$hi --mutate=noE
for re in ${RES:--0.1 1.5}; do
  S=$W/sel_${box}_$re.jsonl; n=$(wc -l < $S)
  run $P mode_box2_check.py review norms $poly $S --box=$lo,$hi --J=30 --points=$n --e=$em
  run $P mode_box2_check.py review norms $poly $S --box=$lo,$hi --J=30 --points=$n --e=$em --mutate=noE
done
echo done
