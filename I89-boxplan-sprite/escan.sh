#!/bin/bash
# the Chebyshev study of section 3: 1, 2 and 4 pieces of e in [1/173, 1/98], block J 45 M 17 on a centre J 45 M 21
cd ~/wfarbox/solver/inner_conv; O=$HOME/outfarbox/logs/escan.jsonl; S=$HOME/outfarbox/states/m33_d100.npz
E0=$(python3 -c "print(1/173)"); E1=$(python3 -c "print(1/98)")
run() { ( ulimit -v 3500000; nice -n 10 env OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 ~/venv/bin/python far_box_plan.py escan --ea=$1 --eb=$2 --N=$3 --J=${J:-45} --M=${M:-17} --Jc=${Jc:-45} --Mc=${Mc:-21} --start=$S --tmp=$HOME/outfarbox/esc_$4 --out=${OUT:-$O} --held=-0.83,-0.37,0.37,0.83 >> $HOME/outfarbox/logs/escan_$4.log 2>&1 ); echo "done $4 rc $?" >> $HOME/outfarbox/logs/escan_done.log; }
run $E0 $E1 17 p1
read A B C <<< $(python3 -c "a=1/173;b=1/98;m=(a+b)/2;print(a,m,b)")
run $A $B 11 p2a; run $B $C 11 p2b
read A B C D E <<< $(python3 -c "a=1/173;b=1/98;h=(b-a)/4;print(*[a+i*h for i in range(5)])")
run $A $B 9 p4a; run $B $C 9 p4b; run $C $D 9 p4c; run $D $E 9 p4d
