#!/bin/bash
# one group (252) in double-double at NODES nodes: B at the nodes, the hybrid, the full map
R=/home/nathan/Source/out-exmat
PY=/home/nathan/Source/venv-1236/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt/cone_group_dd.py
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
N=$1
A="--orbit $R/r1/orbit/orbit.npz --float $R/in/I1326-exist2/s2_n80_h3.npz --c 252 --G 280 --nc 550 --cut 1e-30 --nodes $N --NS 4 --out $R/r7/g252"
date -u '+%F %H:%M bs'
$PY $S bs $A --procs 1 || exit 1
date -u '+%F %H:%M hybrid'
$PY $S hybrid $A || exit 1
date -u '+%F %H:%M map'
$PY $S map $A --mode fast || exit 1
date -u '+%F %H:%M done'
