#!/bin/sh
# usage: worker.sh [LOG]   after LOG shows its exit line, run the queued jobs one at a time, lowest name first, until the queue is empty
O=C:/Users/nathan/Source/out-waves3
[ -n "$1" ] && wait-arriba log -p '^exit [0-9]' $O/logs/$1 --existing --timeout 12h > /dev/null
while :; do
  next=$(ls $O/queue | head -1)
  [ -n "$next" ] || break
  mv $O/queue/$next $O/running/$next 2>/dev/null || continue
  sh $O/running/$next
  mv $O/running/$next $O/done/$next
done
