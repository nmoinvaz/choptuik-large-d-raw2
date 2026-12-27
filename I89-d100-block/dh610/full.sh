#!/bin/bash
# D = 100: every constant of the block at full size, after pre.sh has made the enclosure at X 1.2
O=$HOME/Source/out-farblock; export PATH=$HOME/.local/bin:/usr/bin:/bin; P=$HOME/Source/venv-1326n/bin/python
wait-arriba log --pattern "^x12 rc" $O/pre.rc --timeout 3h > /dev/null 2>&1; grep -q "^x12 rc 0" $O/pre.rc || { echo "no enclosure at X 1.2" >> $O/full.rc; exit 1; }
wait-arriba mem --available-above 28GiB --for 60s --interval 20s --timeout 3h > /dev/null 2>&1 || { echo "no memory" >> $O/full.rc; exit 1; }
cd $O/inner_conv; export OMP_NUM_THREADS=5 OPENBLAS_NUM_THREADS=5; echo "start $(date -u +%T)" >> $O/full.rc
nice -n 6 /usr/bin/time -v $P -u far_weighted_block.py bounds ../c90_73_90_100.npz ../f90.pkl --fields_x=../f90x12.pkl --J=90 --M=33 --M2=167 --Lm=225 --N1=140 --J0=90 --out=../blk_full.json > $O/full.log 2>&1
echo "full rc $? $(date -u +%T)" >> $O/full.rc
