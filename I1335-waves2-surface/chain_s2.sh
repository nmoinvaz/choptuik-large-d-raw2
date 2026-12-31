#!/bin/sh
# usage: chain_s2.sh D L : solve solution 2 at D, sample it, run ring_waves at l = L
O=~/Source/out-waves2; D=$1; L=$2
sh $O/solve_s2.sh $D
sh $O/sample_all.sh 1 $O/bg/s2n $O/s2new/s2_D${D}_solved.rts | cut -c1-400
grep -q '^ok' $O/bg/s2n/s2_D${D}_solved.log && sh $O/run.sh 1 $O/s2r9 "$O/bg/s2n/s2_D${D}_solved_nq1600.npz $L --xmin=0.001 --cfl=0.2"
