#!/bin/bash
# runs review_box5.py subcommands with a mutation; prints the exit code
cd ~/wbox5rev
B=~/inbox5/box5; L=~/inbox5/logs; C4=$HOME/dl4/inputs/box4; CODE=$HOME/outbox5rev/code127
P="nice -n 10 $HOME/venv/bin/python -I solver/inner_conv/review_box5.py"
run() { echo "== $*"; $P "$@" > /tmp/mut.out 2>&1; rc=$?; tail -1 /tmp/mut.out | cut -c1-260; echo "exit $rc"; }
run join $B $L --mutate=nofactor; run join $B $L --mutate=dropnode; run join $B $L --mutate=endpoint; run join $B $L --mutate=cosround
run cover $B --mutate=gap; run cover $B --mutate=dropnode; run cover $B --mutate=endpoint
run tau $B $L --mutate=tauF; run tau $B $L --mutate=tauV; run tau $B $L
run centres $B $B --mutate=centre; run end $B $L --mutate=end; run delta $B hp/data/delta_all.csv --mutate=csvshift; run delta $B hp/data/delta_all.csv --mutate=endpoint
run join45 $B $C4 7.11e-13 --mutate=shift; run record $B $L $CODE --mutate=row
