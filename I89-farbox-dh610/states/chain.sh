#!/bin/bash
cd ~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
timeout 3000 nice -n 10 ~/Source/venv-1326n/bin/python far_box_plan.py chain $HOME/Source/out-farblock/c90_73r_90_100.npz --D=115,130,150 --M=33 --J=90 --prefix=$HOME/Source/out-i89box/states/m33 > ~/Source/out-i89box/states/chain.log 2>&1
echo "rc=$? $(date -u +%H:%M)" >> ~/Source/out-i89box/states/chain_rc.txt
