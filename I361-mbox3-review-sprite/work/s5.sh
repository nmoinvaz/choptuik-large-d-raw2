#!/bin/bash
# s5.sh BOX LIST-OF-E: direct count at each e, both lines, wrong want, noE
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; B=~/inmb3; box=$1; lo=$2; hi=$3; shift 3
export OPENBLAS_NUM_THREADS=1
run(){ echo "== $* ($(date -u +%H:%M:%S))"; nice -n 10 "$@" 2>&1 | tail -4 | cut -c1-300; echo "rc=${PIPESTATUS[0]}"; }
for e in "$@"; do
  run $P mode_box2_check.py review count $B/center/poly_$box.json --box=$lo,$hi --e=$e --a=-0.1 --want=3
  run $P mode_box2_check.py review count $B/center/poly_$box.json --box=$lo,$hi --e=$e --a=1.5 --want=1
done
e=$1
run $P mode_box2_check.py review count $B/center/poly_$box.json --box=$lo,$hi --e=$e --a=-0.1 --want=2
run $P mode_box2_check.py review count $B/center/poly_$box.json --box=$lo,$hi --e=$e --a=-0.1 --want=3 --mutate=noE
echo done
