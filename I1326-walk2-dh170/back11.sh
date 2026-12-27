#!/bin/bash
# usage: back11.sh -- the return test of solution 11 at D 25 with the stop at 1e-11
cd /home/nathan/Source/out-1326walk2 && export TH=6 PYTHONUNBUFFERED=1 && . ./env.sh
date -u '+start %F %T'
/usr/bin/time -v timeout 2h nice -n 10 $PY back11.py st/c11_D25_M113_N2x56+104_1.6_0.177_n1.npz --off=1e-5 --points=st/c11_points.jsonl
echo "exit $?"; date -u '+end %F %T'
