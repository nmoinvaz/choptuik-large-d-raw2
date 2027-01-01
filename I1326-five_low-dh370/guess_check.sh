#!/bin/bash
# guess_check.sh TABLE X,P ...   flow_rings.py ring --guess from each start on one table: where a ring is missing from the net, and the control at a D with the pair
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
F=/home/nathan/Worktrees/choptuik-large-d/five_low/solver/newmath/flow_rings.py
cd /home/nathan/Source/out-five_low
t=$1; shift
for g in "$@"; do echo "guess $g"; nice -n 10 $PY $F ring $t --guess=$g 2>&1 | tail -n 1 | cut -c1-200; done
