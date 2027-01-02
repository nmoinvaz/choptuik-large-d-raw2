#!/bin/bash
# usage: groups.sh NC c   (one group's map at nc NC, skipping finished ones)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PATH=$HOME/.local/bin:$PATH
NC=$1; c=$2
O=/home/nathan/Source/out-srev
[ -f $O/nc$NC/g$(printf %03d $c).json ] && exit 0
exec nice -n 10 /home/nathan/Source/venv-1326k/bin/python /home/nathan/Worktrees/choptuik-large-d/i1326-srev/solver/rt/cone_matrix.py group \
  --orbit $O/data/orbit.npz --float /home/nathan/Source/out-lrev/data/I1326-exist2/s2_n80_h3.npz --c $c --nc $NC --out $O/nc$NC >> $O/log/groups_nc$NC.log 2>&1
