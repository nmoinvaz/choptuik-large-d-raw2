#!/bin/bash
# usage: g2d.sh D ; second-grid solve again from the r12 file with tol=1e-14 (the floor's next step is 1e-15 to 8e-15)
O=/home/nathan/Source/out-six_low
P=/home/nathan/Worktrees/choptuik-large-d/six_low/solver/newmath/flow_period/target/release/flow_period
export OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1
nice -n 10 $P solve $O/r12/s6_$1_G2.txt $O/r17/s6_$1_G2.txt tol=1e-14 it=3 > $O/r17/s6_$1_G2.log 2>&1
echo "$1 G2 rc=$? $(tail -n1 $O/r17/s6_$1_G2.log | cut -c1-110)" >> $O/r17/g2d.log
