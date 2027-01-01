#!/bin/bash
# usage: g2b.sh D GRID ; finish a grid solve that stopped at its step floor (about 1e-15): solve again from its file with tol=5e-15
O=/home/nathan/Source/out-six_low
P=/home/nathan/Worktrees/choptuik-large-d/six_low/solver/newmath/flow_period/target/release/flow_period
export OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1
nice -n 10 $P solve $O/r9/s6_$1_$2.txt $O/r12/s6_$1_$2.txt tol=5e-15 it=4 > $O/r12/s6_$1_$2.log 2>&1
echo "$1 $2 rc=$? $(tail -n1 $O/r12/s6_$1_$2.log | cut -c1-110)"
