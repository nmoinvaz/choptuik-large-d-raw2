#!/bin/bash
cd /home/nathan/Source/out-midcount
export OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1 FLOW_BIN=/home/nathan/Source/out-midcount/prog2/target/release/flow_period STEP0=0.25 MAXSTEP=0.5 MINSTEP=0.01
B=$FLOW_BIN; P=chain/s5G1
nice -n 10 $B solve in/s5_7.5_G2.txt $P/s5_7.5_G1.txt n0=20 nn=24 nf=18 k=50 > $P/regrid75.log 2>&1
nice -n 10 $B solve in/s5_7.25_G2.txt $P/s5_7.25_G1.txt n0=20 nn=24 nf=18 k=50 > $P/regrid725.log 2>&1
nice -n 10 $B solve in/s5_7_G2.txt $P/s5_7_G1.txt n0=20 nn=24 nf=18 k=50 > $P/regrid7.log 2>&1
nice -n 10 python3 walk.py 5 G1 $P $P/s5_7_G1.txt $P/s5_7.25_G1.txt $P/s5_7.5_G1.txt -- 8 9 10 11 12
