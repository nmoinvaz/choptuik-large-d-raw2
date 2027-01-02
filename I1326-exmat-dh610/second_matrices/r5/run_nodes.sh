#!/bin/bash
# one group at a given node count: run_nodes.sh NODES C
R=/home/nathan/Source/out-exmat
cd /home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
nice -n 10 /home/nathan/Source/venv-1236/bin/python cone_matrix.py group --orbit $R/r1/orbit/orbit.npz --float $R/in/I1326-exist2/s2_n80_h3.npz --c $2 --G 280 --nc 550 --NS 4 --times $1 --cut 1e-30 --dd --out $R/r5/n$1_c$2 > $R/r5/n$1_c$2.log 2>&1
