#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/cascade
for x in "$@"; do
  NIT=40 nice -n 10 $PY -B solver/newmath/cascade.py border /home/nathan/Source/out-cascade/r1p2/dsf_2_4.npz -1e-3 1e-3 /home/nathan/Source/out-cascade/r2/x2_$x.npz --amp --x2=$x --smax=24 > /home/nathan/Source/out-cascade/r2/x2_$x.log 2>&1
done
