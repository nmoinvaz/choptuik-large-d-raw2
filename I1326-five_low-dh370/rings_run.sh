#!/bin/bash
# rings_run.sh SOL GRID D1 D2 ...   metric table, check and rings of each walk state, each table's rows into parts/r_SOL_D_GRID.csv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1 PATH=$HOME/.local/bin:$PATH
PY=/home/nathan/Source/venv-1326k/bin/python
F=/home/nathan/Worktrees/choptuik-large-d/five_low/solver/newmath/flow_rings.py
cd /home/nathan/Source/out-five_low
sol=$1; grid=$2; shift 2
for d in "$@"; do
  t=met/s${sol}_${d}_${grid}.npz
  [ -f $t ] || nice -n 10 $PY $F table sol/w${sol}_${d}_${grid}.txt $t || exit 1
  nice -n 10 $PY $F check $t
  nice -n 10 $PY $F ring $t --csv=parts/r_${sol}_${d}_${grid}.csv
done
