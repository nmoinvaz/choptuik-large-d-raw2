#!/bin/bash
# sp12_walk.sh START D...: solve at each D from the previous state on the D 12 grid (n0 24, nn 24, nf 18, k 50), then the false-mode check for the D in FMSET
B=$HOME/Worktrees/choptuik-large-d/aim2p/solver/newmath/flow_cascade/target/release/flow_cascade
cd /home/nathan/Source/out-aim2p
prev=$1; shift
for d in "$@"; do
  $B solve $prev walk/sp12d/D$d.txt d=$d n0=24 nn=24 nf=18 k=50 > walk/sp12d/D$d.log 2>&1 || { echo "FAILED at D $d"; exit 1; }
  prev=walk/sp12d/D$d.txt
  case " $FMSET " in *" $d "*) walk/fm.sh D${d}sp12 $prev 30 44 > walk/fm_D${d}sp12.out 2>&1;; esac
done
