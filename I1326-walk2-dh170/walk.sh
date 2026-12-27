#!/bin/bash
# usage: walk.sh SOL D  -- one D of the walk of solution SOL (7 or 8), 6 threads, 2 h
cd /home/nathan/Source/out-1326walk2 && export TH=6 PYTHONUNBUFFERED=1 && . ./env.sh
S=st; k=$1; D=$2
case $k in
 7) L=$(ls $S/x7_D1[1-3]*_M89_*.npz $S/x7_D14.25_M81_*.npz $S/x7_D1[5-7]_*.npz 2>/dev/null | paste -sd, -); H=15;;
 8) L=$(ls $S/x8_D17.6_M89_*.npz $S/x8_D18.3_M89_N2x39*.npz $S/x8_D19_M81_N3x40*.npz $S/x8_D2[0-3]_*.npz 2>/dev/null | paste -sd, -); H=23;;
esac
[ -n "$LIST" ] && L=$LIST
date -u '+start %F %T'; echo "states $L"
/usr/bin/time -v timeout 2h nice -n 10 $CHAIN walk $S/x$k $D $L --exact --harm=$H --cone=64
echo "exit $?"; date -u '+end %F %T'
