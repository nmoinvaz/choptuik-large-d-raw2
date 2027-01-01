#!/bin/bash
# merge_period.sh : after `flow_period.py table ACC --write` (which writes this folder's rows only), put the original files back and append the new rows
W=/home/nathan/Worktrees/choptuik-large-d/six_low/solver/newmath; O=/home/nathan/Source/out-six_low/csv_orig
for f in flow_period.csv flow_period_solves.csv flow_period_newton.csv; do
  tail -n +2 $W/$f | grep -v -x -F -f <(tail -n +1 $O/$f) > /tmp/new_$f.tmp || true
  cp $O/$f $W/$f.merged; cat /tmp/new_$f.tmp >> $W/$f.merged; mv $W/$f.merged $W/$f
  echo "$f: $(wc -l < $O/$f) -> $(wc -l < $W/$f)"; rm -f /tmp/new_$f.tmp
done
