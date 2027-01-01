#!/bin/bash
# flow_period at D 7.2 from the polynomial through six flow solutions, grids G1 and G2 (2 threads)
export RAYON_NUM_THREADS=2
cd ~/Source/out-s6low/f2
P=~/Source/out-s6low/flowsrc/solver/newmath/flow_period/target/release/flow_period
for g in G1 G2; do
  if [ $g = G1 ]; then K="n0=20 nn=24 nf=18 k=50"; else K="n0=26 nn=30 nf=22 k=60"; fi
  echo "$P solve pred_6.txt sol_$g.txt $K" > cmd_$g
  /usr/bin/time -v nice -n 10 $P solve pred_6.txt sol_$g.txt $K > log_$g 2>&1
  echo "exit $? $(date -u +%H:%M)" > done_$g
done
echo "all $(date -u +%H:%M)" > done
