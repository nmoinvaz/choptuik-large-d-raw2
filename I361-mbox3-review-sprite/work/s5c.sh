#!/bin/bash
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; B=~/inmb3; export OPENBLAS_NUM_THREADS=1
run(){ echo "== $* ($(date -u +%H:%M:%S))"; nice -n 10 "$@" 2>&1 | tail -3 | cut -c1-300; echo "rc=${PIPESTATUS[0]}"; }
run $P mode_box2_check.py review count $B/center/poly_b1.json --box=9/10000,11/10000 --e=9/10000 --a=-0.1 --b=100 --want=3
run $P mode_box2_check.py review count $B/center/poly_b2.json --box=11/10000,13/10000 --e=13/10000 --a=-0.1 --b=110 --want=3
echo done
