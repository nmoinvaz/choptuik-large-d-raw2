#!/bin/bash
# walk.sh START TAG D1 D2 ...: solve at each D from the previous state
B=$HOME/Worktrees/choptuik-large-d/aim2p/solver/newmath/flow_cascade/target/release/flow_cascade
prev=$1; tag=$2; shift 2
for d in "$@"; do
  out=walk/${tag}_D$d.txt
  $B solve $prev $out d=$d > walk/${tag}_D$d.log 2>&1 || { echo "FAILED at D $d"; exit 1; }
  prev=$out
done
