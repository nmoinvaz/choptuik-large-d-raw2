#!/bin/bash
# solve67.sh START OUT THREADS [key=value ...]: flow_period solve, fine grid, 15 steps, in the background
S=$1; O=$2; T=$3; shift 3
P=/home/nathan/Source/out-flow67/fp/solver/newmath/flow_period/target/release/flow_period
RAYON_NUM_THREADS=$T setsid nohup nice -n 10 $P solve $S $O it=15 n0=26 nn=30 nf=22 k=60 "$@" > ${O%.txt}.log 2>&1 < /dev/null &
