#!/bin/bash
# usage: solve11.sh  -- solution 11 at D 25, one more layout, its point record and its return test
cd /home/nathan/Source/out-1326walk2 && export TH=6 PYTHONUNBUFFERED=1 && . ./env.sh
S=st; date -u '+start %F %T'
X=$S/c11_D25_M113_N2x50+104_1.6_0.177_n1.npz
/usr/bin/time -v timeout 2h nice -n 10 $CHAIN solve $X 25 113:2x56+104:1.6:0.177:n1:0.2 --exact --it=20 --tol=1e-11 --out=$S/c11
echo "exit $?"
jq -c 'select(.D=="25")' $S/c11.jsonl > run/c11_25.jsonl; rm -f $S/c11_points.jsonl
$PY $W/solver/inner_conv/log_colloc.py steps $S/c11_points.jsonl run/c11_25.jsonl
/usr/bin/time -v timeout 2h nice -n 10 $TEST back $S/c11_D25_M113_N2x56+104_1.6_0.177_n1.npz --off=1e-5 --points=$S/c11_points.jsonl
echo "exit $?"; date -u '+end %F %T'
