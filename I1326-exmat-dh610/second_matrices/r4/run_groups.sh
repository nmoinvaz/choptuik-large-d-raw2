#!/bin/bash
# groups 0..279 with DN in double-double and the cut 1e-30, 12 at a time (restartable: skips finished groups)
R=/home/nathan/Source/out-exmat
cd /home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
one() {
  c=$1
  [ -f $R/r4/groups/g$(printf %03d $c).npz ] && exit 0
  nice -n 10 /home/nathan/Source/venv-1236/bin/python cone_matrix.py group --orbit $R/r1/orbit/orbit.npz --float $R/in/I1326-exist2/s2_n80_h3.npz --c $c --G 280 --nc 550 --NS 4 --times 8 --cut 1e-30 --dd --out $R/r4/groups >> $R/r4/groups_log.txt 2>&1
}
export -f one; export R
seq 0 279 | xargs -P 12 -I{} bash -c 'one {}'
