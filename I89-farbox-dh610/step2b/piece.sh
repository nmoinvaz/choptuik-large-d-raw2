#!/bin/bash
cd ~/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
timeout 3000 nice -n 10 ~/Source/venv-1326n/bin/python far_box_fft.py piece --fields=$HOME/Source/out-farblock/f90r.pkl --J=11 --M2=158 --Lm=216 --N1=140 --J0=90 > ~/Source/out-i89box/step2b/piece_own.json 2> ~/Source/out-i89box/step2b/piece_own.err
echo "rc=$? $(date -u +%H:%M)" > ~/Source/out-i89box/step2b/piece_rc.txt
