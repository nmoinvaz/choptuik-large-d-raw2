#!/bin/bash
# usage: back.sh STATE POINTS.jsonl -- the return test of log_inputs.py at 6 threads
cd /home/nathan/Source/out-1326walk2 && export TH=6 PYTHONUNBUFFERED=1 && . ./env.sh
date -u '+start %F %T'
/usr/bin/time -v timeout 2h nice -n 10 $TEST back $1 --off=1e-5 --points=$2
echo "exit $?"; date -u '+end %F %T'
