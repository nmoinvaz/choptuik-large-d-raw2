#!/bin/bash
# starts.sh D: residual of the predicted start at D for choices of nodes and of cmin (one Newton step each)
. /Users/nathan/Source/out-flow6/lib.sh; cd $O; d=$1
try() { n=$1; cm=$2; shift 2
  run 9 predict diag/t.txt "$@" d=$d cmin=$cm > /dev/null
  run 9 solve diag/t.txt diag/t_out.txt $G1 it=1 > diag/t.log 2>&1
  echo "$n cmin $cm: $(grep 'it 0' diag/t.log | sed -E 's/  it 0 //; s/ period.*//')"; }
f() { for x in "$@"; do echo walk/s6_$x.txt; done; }
for cm in -1 -1.5 -2 -3; do try 4nodes $cm $(f 5.4 5.45 5.55 5.6); done
try 2nodes -2 $(f 5.4 5.45)
try 3nodes -2 $(f 5.4 5.45 5.55)
try 5nodes -2 $(f 5.4 5.45 5.55 5.6 5.7)
try 6nodes -2 $(f 5.4 5.45 5.55 5.6 5.7 5.8)
