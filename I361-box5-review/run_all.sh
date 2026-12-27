#!/bin/bash
cd ~/wbox5rev
B=~/inbox5/box5; L=~/inbox5/logs; C4=$HOME/dl4/inputs/box4; CODE=$HOME/outbox5rev/code127; W=~/outbox5rev/wide_cache.jsonl
P="nice -n 10 $HOME/venv/bin/python -I solver/inner_conv/review_box5.py"
run() { echo "== review_box5.py $*"; $P "$@" > /tmp/ra.out 2>&1; rc=$?; tail -2 /tmp/ra.out | cut -c1-330; echo "exit $rc"; }
run join $B $L; run cover $B; run tau $B $L; run tauweights $B 90 130 $W 0,1,2,3,4,10,20,30,45,60 $L; run wide $B 90 130 $W 0,1,2,3,4,10,20,30,45,60
run centres $B $B; run end $B $L; run delta $B hp/data/delta_all.csv; run join45 $B $C4 7.11e-13; run record $B $L $CODE
