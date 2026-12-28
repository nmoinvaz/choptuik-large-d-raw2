#!/bin/bash
# one D 100 node at M 37, lean d_N, at T threads (T = $1)
T=$1; O=$HOME/Source/out-i89box/partE/stages; R=$HOME/Source/out-farblock; P=$HOME/Source/venv-1326n/bin/python
export OPENBLAS_NUM_THREADS=$T OMP_NUM_THREADS=$T PATH=$HOME/.local/bin:/usr/bin:/bin
mkdir -p $O/enc$T; cd $HOME/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv || exit 9
echo "start $T $(date -u +%T)" >> $O/run.rc
timeout 10800 /usr/bin/time -v $P -u far_box_node.py run --center=$R/c90_73r_90_100.npz --enclose=1 --tmp=$O/enc$T --J=90 --M=37 --M2=158 --Lm=216 --N1=140 --J0=90 --lean=1 --out=$O/node$T.json > $O/node$T.log 2>&1
echo "run$T rc $? $(date -u +%T)" >> $O/run.rc
