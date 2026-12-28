#!/bin/bash
# one full-size D 100 node at 8 threads
O=$HOME/Source/out-i89box/step5; R=$HOME/Source/out-farblock; P=$HOME/Source/venv-1326n/bin/python
export OPENBLAS_NUM_THREADS=8 OMP_NUM_THREADS=8 PATH=$HOME/.local/bin:/usr/bin:/bin
mkdir -p $O/enc8; cd $HOME/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv || exit 9
echo "start $(date -u +%T)" >> $O/run8.rc
nice -n 10 timeout 10800 /usr/bin/time -v $P -u far_box_node.py run --center=$R/c90_73r_90_100.npz --enclose=1 --tmp=$O/enc8 --J=90 --M=29 --M2=158 --Lm=216 --N1=140 --J0=90 --out=$O/node8.json --ref=$R/blk_full3.json > $O/node8.log 2>&1
echo "run8 rc $? $(date -u +%T)" >> $O/run8.rc
