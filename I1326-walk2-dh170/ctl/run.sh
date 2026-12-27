#!/bin/bash
# usage: run.sh TH TAG  (control solve of solution 7 at D 12.2 from the M 89 states of D 12.7 and 13.2)
cd /home/nathan/Source/out-1326walk2 && export TH=$1 && . ./env.sh
mkdir -p ctl/$2 && cd ctl/$2
S=/home/nathan/Source/out-1326walk2/st
date -u '+start %F %T'
/usr/bin/time -v timeout 2h nice -n 10 $CHAIN solve $S/x7_D12.7_M89_N5x36+74_1.3_0.0389_n1.npz,$S/x7_D13.2_M89_N4x36+71_1.3_0.0452_n1.npz 12.2 89:5x36+78:1.3:auto --exact --it=20 --out=c7_$2
echo "exit $?"; date -u '+end %F %T'
