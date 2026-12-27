#!/bin/bash
# usage: solve10c.sh -- solution 10: D 22 and D 23 from their series states (M 105, 2x50+78), then D 20.2 from the three states 21, 22, 23
cd /home/nathan/Source/out-1326walk2 && export TH=6 PYTHONUNBUFFERED=1 && . ./env.sh
S=st; date -u '+start %F %T'
for D in 22 23; do
  F=$(ls $S/s10_D${D}_M89_J*_a0.048.txt)
  /usr/bin/time -v timeout 2h nice -n 10 $CHAIN solve $F $D 97:2x50+78:1.6:auto:n1:0.2 105:2x50+78:1.6:auto:n1:0.2 --exact --it=20 --out=$S/c10
  echo "exit $? D $D"; date -u '+%F %T'
done
L=$(ls $S/c10_D21_M105_N2x50+78_*.npz $S/c10_D22_M105_N2x50+78_*.npz $S/c10_D23_M105_N2x50+78_*.npz | paste -sd, -); echo "states $L"
/usr/bin/time -v timeout 2h nice -n 10 $CHAIN solve $L 20.2 105:2x50+78:1.6:auto:n1:0.2 113:2x50+78:1.6:auto:n1:0.2 113:2x56+86:1.6:auto:n1:0.2 113:2x62+96:1.6:auto:n1:0.2 --exact --it=20 --out=$S/c10
echo "exit $?"; date -u '+end %F %T'
