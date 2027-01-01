#!/bin/bash
# rings_run.sh SOL GRID D1 D2 ...   metric table, check and rings of each solution into parts/r_SOL_D_GRID.csv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 PATH=$HOME/.local/bin:$PATH
PY=/home/nathan/Source/venv-1326s5/bin/python
F=/home/nathan/Worktrees/choptuik-large-d/ringfix/solver/newmath/flow_rings.py
B=/home/nathan/Source/out-ringfix/bin/flow_period
cd /home/nathan/Source/out-ringfix
sol=$1; grid=$2; shift 2
for d in "$@"; do
  t=met/s${sol}_${d}_${grid}.npz
  [ -f $t ] || nice -n 10 $PY $F table sol/w${sol}_${d}_${grid}.txt $t --bin=$B || exit 1
  nice -n 10 $PY $F ring $t --csv=parts/r_${sol}_${d}_${grid}.csv
done
