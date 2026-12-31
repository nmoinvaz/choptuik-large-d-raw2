#!/bin/bash
# the independent program's step from the light cone to the last node, solution 4 on 128 points at five D; stopped after that line
cd ~/Source/out-s4rev; P=~/Source/venv-1336dd/bin/python; I=~/Worktrees/choptuik-large-d/low4/solver/rt/review/rt_indep.py; S=~/Source/out-low4/s4walk; export VECLIB_MAXIMUM_THREADS=1
one() { timeout 420 $P -u -B $I $2 --dps=45 --kc=260 --ks=260 --kt=160 > cone_$1.log 2>&1 & p=$!; while kill -0 $p 2>/dev/null; do grep -q "^cone series" cone_$1.log && { kill $p; break; }; sleep 3; done; echo "$1 $(grep "^cone series" cone_$1.log | head -1 | cut -c1-150)" >> cones.txt; }
one 4.6 $S/fine128b/4.6.rts & one 4.4 $S/fine128b/4.4.rts & one 4.2 $S/fine128b/4.2.rts & wait; one 4.0 $S/fine128b/4.rts & one 4.0other $S/nodes128/4.rts & wait
echo done >> endcones
