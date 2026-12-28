#!/bin/bash
cd ~/wboxjoin/solver/inner_conv; L=$HOME/outboxjoin/logs_cone; mkdir -p $L
P=~/inboxjoin/box5_poly.json
for m in none nochange nodes; do
  mkdir -p /tmp/cf_$m; a=""; [ $m != none ] && a="--mutate=$m"
  nice -n 10 ~/venv/bin/python far_box_cone.py check $P --tmp=/tmp/cf_$m $a > $L/check_$m.log 2>&1; echo "exit $?" >> $L/check_$m.log
done
nice -n 10 ~/venv/bin/python far_box_cone.py run $P --box=1/198,1/173 --rnew=1.0296e-14 --sub=2 --maxdepth=0 --procs=2 --mutate=cone > $L/run_box5_mutate_cone.log 2>&1; echo "exit $?" >> $L/run_box5_mutate_cone.log
nice -n 10 ~/venv/bin/python far_box_cone.py run $P --box=1/198,1/173 --rnew=1.0296e-14 --sub=2 --maxdepth=0 --procs=2 --mutate=nochange > $L/run_box5_mutate_nochange.log 2>&1; echo "exit $?" >> $L/run_box5_mutate_nochange.log
