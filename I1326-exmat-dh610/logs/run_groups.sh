#!/bin/bash
# one group per call, skipping groups that have their json already
export PATH=$HOME/.local/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
c=$1
O=/home/nathan/Source/out-exmat/r1
[ -f $O/groups/g$(printf %03d $c).json ] && exit 0
exec nice -n 10 /home/nathan/Source/venv-1236/bin/python /home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt/cone_matrix.py group \
  --orbit $O/orbit/orbit.npz --float /home/nathan/Source/out-exmat/in/I1326-exist2/s2_n80_h3.npz --c $c --nc 550 --out $O/groups \
  >> $O/groups_log.txt 2>&1
