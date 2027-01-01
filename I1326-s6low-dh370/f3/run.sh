#!/bin/bash
# flow_period at D 7.4 on grid G2 from the flow solve on G1 (4 threads)
export RAYON_NUM_THREADS=4
cd ~/Source/out-s6low/f3
P=~/Source/out-s6low/flowsrc/solver/newmath/flow_period/target/release/flow_period
echo "$P solve ../flow/s6_7.4.txt sol_G2.txt n0=26 nn=30 nf=22 k=60" > cmd
/usr/bin/time -v nice -n 10 $P solve ../flow/s6_7.4.txt sol_G2.txt n0=26 nn=30 nf=22 k=60 > log 2>&1
echo "exit $? $(date -u +%H:%M)" > done
