#!/bin/bash
cd /Users/nathan/Source/out-second5/r4
run() { nice -n 10 /Users/nathan/Source/venv-1326k/bin/python /Users/nathan/Worktrees/choptuik-large-d/second5/solver/newmath/polar_period/controls.py --exe /Users/nathan/Source/out-second5/polar --flow /Users/nathan/Source/out-second5/in/flow/s1_4_G3.txt --work /Users/nathan/Source/out-second5/r4/controls$3 --set $1 $2 > controls$3.log 2>&1; echo "exit $?" >> controls$3.log; }
(run coefficient "" _coefficient; run coefficient "--mutate same" _coefficient_same) &
run kink "" _kink
wait
echo done > controls_done.log
