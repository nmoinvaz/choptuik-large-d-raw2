#!/bin/bash
cd $HOME/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv || exit 9
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
C=$HOME/Source/raw-1331-push/I89-d100-dh170/centres/c70_57_70_100.npz; F=$HOME/Source/choptuik-large-d-raw2/I89-farblock-sprite/f70.pkl
s=$(date +%s); timeout 1800 nice -n 10 $HOME/Source/venv-1326n/bin/python far_weighted_block.py bounds $C $F --J=24 --M=9 --M2=21 --Lm=60 --N1=60 --J0=45 --out=$HOME/Source/out-i89box/step0/bounds_A24.json > $HOME/Source/out-i89box/step0/bounds_A24.log 2>&1
echo "bounds_A24 rc $? $(( $(date +%s) - s )) s" >> $HOME/Source/out-i89box/step0/rc2.txt
