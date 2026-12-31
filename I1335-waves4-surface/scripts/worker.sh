#!/bin/sh
# usage: worker.sh   run the queued jobs one at a time, lowest name first, until the queue is empty
O=C:/Users/nathan/Source/out-waves4
while :; do
  next=$(ls $O/queue | head -1)
  [ -n "$next" ] || break
  mv $O/queue/$next $O/running/$next 2>/dev/null || continue
  sh $O/running/$next
  mv $O/running/$next $O/done/$next
done
