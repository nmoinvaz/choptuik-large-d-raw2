#!/bin/bash
# usage: scaling.sh BITS...: python and fast (1 thread) on a small case at each width, alternating; appends to ${SCAL:-scaling.txt}
cd /home/nathan/Worktrees/choptuik-large-d/wip-i1332-fast/solver/cauchy
export OUTER_FAST=${OUTER_FAST:-$PWD/outer_fast/target/release/outerfast} OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 OUTER_CONE=/home/nathan/Source/out-1332g/data/cone_data.csv
PY=/home/nathan/Source/venv-1326k/bin/python
O=/home/nathan/Source/out-1332fast/cmp
for bits in "$@"; do
  for mode in py fast; do
    o=""; [ $mode = fast ] && o="--fast --threads=1"
    a=$(date +%s.%N)
    nice -n 10 $PY outer_patch.py run 12:64:4 --s0=0.12 --J=40 --Jc=150 --tol=1e-40 --bits=$bits --send=1 $o > $O/scal_${mode}_$bits.last 2>&1
    b=$(date +%s.%N)
    steps=$(grep -o '"steps": [0-9]*' $O/scal_${mode}_$bits.last | grep -o '[0-9]*$')
    echo "$bits $mode $(echo "$b - $a" | bc -l) $steps $(date -u +%H:%M)" >> $O/${SCAL:-scaling.txt}
  done
done
