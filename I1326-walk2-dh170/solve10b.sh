#!/bin/bash
# usage: solve10.sh [D] [STATES]  -- solution 10 at D ${1:-20.6} from the D 21 state, four solves
cd /home/nathan/Source/out-1326walk2 && export TH=6 PYTHONUNBUFFERED=1 && . ./env.sh
S=st; ST=${2:-$S/c10_D21_M113_N2x56+86_1.6_0.121_n1.npz}; date -u '+start %F %T'
/usr/bin/time -v timeout 2h nice -n 10 $CHAIN solve $ST ${1:-20.6} 105:2x50+78:1.6:auto:n1:0.2 113:2x50+78:1.6:auto:n1:0.2 113:2x56+86:1.6:auto:n1:0.2 113:2x62+96:1.6:auto:n1:0.2 --exact --it=8 --out=$S/c10
echo "exit $?"; date -u '+end %F %T'
