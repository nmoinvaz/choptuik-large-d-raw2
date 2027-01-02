#!/bin/bash
# g2chain.sh D... : each D on the second grid from the first-grid state of the same D (regrid, no change of D)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
cd /home/nathan/Source/out-ringfifth
P=/home/nathan/Source/out-ringfifth/flow_period_bin
for d in "$@"; do
  $P solve sol/w5_${d}_G1.txt sol/w5_${d}_G2.txt n0=26 nn=30 nf=22 k=60 > logs/s5_${d}_G2_walk.log 2>&1
  echo "5 G2 $d rc=$? $(tail -1 logs/s5_${d}_G2_walk.log | cut -c1-120)"
done
