#!/bin/bash
# D = 100: every constant of the block at full size at the refined center c90_73r, from a full checkout of the branch (77d5b5b0d)
O=$HOME/Source/out-farblock; export PATH=$HOME/.local/bin:/usr/bin:/bin; P=$HOME/Source/venv-1326n/bin/python
cd $HOME/Source/choptuik-89blk/solver/inner_conv || exit 9
export OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6; echo "start $(date -u +%T)" >> $O/full3.rc
nice -n 5 /usr/bin/time -v $P -u far_weighted_block.py bounds $O/c90_73r_90_100.npz $O/f90r.pkl --fields_x=$O/f90rx12.pkl --J=90 --M=33 --M2=167 --Lm=225 --N1=140 --J0=90 --out=$O/blk_full3.json > $O/full3.log 2>&1
echo "full3 rc $? $(date -u +%T)" >> $O/full3.rc
