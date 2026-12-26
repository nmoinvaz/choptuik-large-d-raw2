#!/bin/sh
m=$1
if [ "$m" = none ]; then a=""; else a="--mutate=$m"; fi
( ulimit -v 3000000; nice -n 10 ~/venv/bin/python ~/wfarrev/solver/inner_conv/far_weighted_review.py check --state=/home/sprite/outfarrev/states/u_13_90_100.npz $a > ~/outfarrev/mut/$m.log 2>&1; echo "exit $?" >> ~/outfarrev/mut/$m.log )
