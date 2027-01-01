#!/bin/bash
cd /home/nathan/Source/out-cascade_dd
export CASCADE_DD_BIN=$PWD/target/release/flow_cascade CASCADE_DD_OUT=$PWD/r7
P=/home/nathan/Source/venv-1236/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/cascade_dd/solver/newmath/cascade_dd.py
for v in 1e-8 1e-11 1e-14; do
  $P $S bisect pol/s2.txt r4_s2modes.npz --vec=0,3,1,2 --base=0,0,$v,0 --lo=$(python3 -c "print(-0.3*$v)") --hi=$(python3 -c "print(0.3*$v)") --rounds=14 --tag=L$v > r7/L$v.log 2>&1
done
