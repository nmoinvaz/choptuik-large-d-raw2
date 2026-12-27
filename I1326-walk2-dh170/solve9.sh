#!/bin/bash
# usage: solve9.sh  -- solution 9 at D 21 again
cd /home/nathan/Source/out-1326walk2 && export TH=6 PYTHONUNBUFFERED=1 && . ./env.sh
S=st; date -u '+start %F %T'
/usr/bin/time -v timeout 2h nice -n 10 $CHAIN solve $S/x9_D21_M89_N3x40+70_1.3_0.141_n1.npz 21 89:3x40+70:1.3:0.141 97:3x40+70:1.3:0.141 97:3x44+78:1.3:0.141 --exact --it=20 --out=$S/c9
echo "exit $?"; date -u '+end %F %T'
