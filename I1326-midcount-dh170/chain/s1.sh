#!/bin/bash
cd /home/nathan/Source/out-midcount
export OPENBLAS_NUM_THREADS=1 RAYON_NUM_THREADS=1 FLOW_BIN=/home/nathan/Source/out-midcount/prog2/target/release/flow_period STEP0=0.4 MAXSTEP=1.0 MINSTEP=0.02
B=$FLOW_BIN
[ -s chain/s1G1/s1_4_G1.txt ] || nice -n 10 $B solve in/s1_4.txt chain/s1G1/s1_4_G1.txt n0=20 nn=24 nf=18 k=50 > chain/s1G1/regrid.log 2>&1
grep -h "SOLVED" chain/s1G1/regrid.log | cut -c1-80
P=chain/s1G1
nice -n 10 $B solve $P/s1_4_G1.txt $P/s1_4.2_G1.txt d=4.2 > $P/seed1.log 2>&1
nice -n 10 $B solve $P/s1_4.2_G1.txt $P/s1_4.4_G1.txt d=4.4 > $P/seed2.log 2>&1
nice -n 10 python3 walk.py 1 G1 $P $P/s1_4_G1.txt $P/s1_4.2_G1.txt $P/s1_4.4_G1.txt -- 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
