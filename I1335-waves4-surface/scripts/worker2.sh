#!/bin/sh
# usage: worker2.sh   run the jobs of queue2 one at a time, lowest name first, until none is left unclaimed; mkdir claims a job, since two mv of one file can both succeed here
O=C:/Users/nathan/Source/out-waves4
while :; do
  next=
  for f in $(ls $O/queue2); do mkdir $O/lock/$f 2>/dev/null && { next=$f; break; }; done
  [ -n "$next" ] || break
  mv $O/queue2/$next $O/running/$next
  sh $O/running/$next
  mv $O/running/$next $O/done/$next
done
