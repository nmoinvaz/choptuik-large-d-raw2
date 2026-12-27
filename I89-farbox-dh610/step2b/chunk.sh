#!/bin/bash
cd ~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
timeout 1500 nice -n 10 ~/Source/venv-1326n/bin/python far_box_fft.py chunk --fields=$HOME/Source/out-farblock/f90r.pkl --nc=96 > ~/Source/out-i89box/step2b/chunk_own.json 2> ~/Source/out-i89box/step2b/chunk_own.err
echo "rc=$?" > ~/Source/out-i89box/step2b/chunk_rc.txt
