#!/bin/bash
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; W=~/outmbox3rev/work; B=~/inmb3; F=$B/center/f2b1.npz
L15=$(ls $B/lines/b1/*p15*.jsonl | tr '\n' ' ')
for c in cert_b1 cert_b1_bigr cert_b1_box; do echo "== cover b1 1.5 with $c"; nice -n 10 $P mode_box_review.py cover $B/center/poly_b1.json $L15 --re=1.5 --fields=$F --cert=$W/$c.json 2>&1 | tail -3 | cut -c1-250; echo "rc=${PIPESTATUS[0]}"; done
