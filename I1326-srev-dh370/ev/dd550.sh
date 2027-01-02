#!/bin/bash
set -e
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=/home/nathan/Source/out-srev
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Worktrees/choptuik-large-d/i1326-srev
A="--gdir $O/in/groups --vec $O/nc550_vec.npz --be dd"
date -u +%T
nice -n 10 $PY solver/rt/s_review.py run $A --c 13 --out $O/dd550_c13
date -u +%T
nice -n 10 $PY solver/rt/s_review.py run $A --c 13,145,253 --b 0,50,100,200,252 --out $O/dd550_sel
date -u +%T
