#!/bin/bash
cd ~/outmbox3rev/prop; export PYTHONPATH=~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; B=~/inmb3; O=~/outmbox3rev/plant; F=$B/center/f2b1.npz; f=$B/lines/b1/mm5_b1_m01_4.jsonl
L=$(ls $B/lines/b1/*.jsonl | grep -v p15 | tr '\n' ' '); LL=$(echo $L | sed "s#$f##")
t(){ n=$1; shift; out=$(nice -n 10 $P mode_path_strict.py "$@" --re=-0.1 2>&1 | tail -1 | cut -c1-160); echo "$n: rc=${PIPESTATUS[0]} $out"; }
t clean $F $L
t "one b2 record" $F $L $O/b2one.jsonl
t "one wrong hash" $F $LL $O/wronghash1.jsonl
t "r 0.19" $F $LL $O/bigr.jsonl
t "other code/J/M2/box string" $F $LL $O/oddmeta.jsonl
t "all wrong but one" $F $(ls $O/wh_*.jsonl | grep -v mm5_b1_m01_4) $f
t "drop" $F $L --mutate=drop
