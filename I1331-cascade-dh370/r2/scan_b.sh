#!/bin/bash
# usage: scan_b.sh B ... ; one border run per b on solution 2 at eps 1e-3
cd /home/nathan/Worktrees/choptuik-large-d/cascade
for b in "$@"; do
  NIT=26 nice -n 10 $PY -B solver/newmath/cascade.py border /home/nathan/Source/out-cascade/r1p2/dsf_2_4.npz 1.50 1.60 /home/nathan/Source/out-cascade/r2/border_s2_b$b.npz --eps=1e-3 --smax=24 --b=$b --idx=3 > /home/nathan/Source/out-cascade/r2/border_s2_b$b.log 2>&1
done
