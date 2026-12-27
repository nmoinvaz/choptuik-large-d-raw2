#!/bin/bash
# D = 100: every constant of the block at full size, from a full checkout of the branch (77d5b5b0d)
O=$HOME/Source/out-farblock; export PATH=$HOME/.local/bin:/usr/bin:/bin; P=$HOME/Source/venv-1326n/bin/python
cd $HOME/Source/choptuik-89blk/solver/inner_conv || exit 9
wait-arriba mem --available-above 28GiB --for 60s --interval 20s --timeout 3h > /dev/null 2>&1 || { echo "no memory" >> $O/full2.rc; exit 1; }
export OMP_NUM_THREADS=5 OPENBLAS_NUM_THREADS=5; echo "start $(date -u +%T)" >> $O/full2.rc
nice -n 6 /usr/bin/time -v $P -u far_weighted_block.py bounds $O/c90_73_90_100.npz $O/f90.pkl --fields_x=$O/f90x12.pkl --J=90 --M=33 --M2=167 --Lm=225 --N1=140 --J0=90 --out=$O/blk_full.json > $O/full2.log 2>&1
echo "full2 rc $? $(date -u +%T)" >> $O/full2.rc
