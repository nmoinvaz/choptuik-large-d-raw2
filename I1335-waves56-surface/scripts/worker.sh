#!/bin/sh
# takes queued runs in order of file name until the queue holds a file named stop
O=C:/Users/nathan/Source/out-waves56
while [ ! -e $O/queue/stop ]; do
  ran=
  for f in $O/queue/*; do
    [ -f "$f" ] || continue
    set -- $(cat "$f")
    bg=$4
    [ -f "$bg" ] && b=$(basename "$bg" .npz) && grep -q "^exit 0" $O/logs/sample_${b%_nq*}.log || continue
    mkdir $O/lock/$1 2>/dev/null || continue
    $O/job.sh "$@"
    echo "$1 $(tail -1 $O/logs/$1.log)"
    ran=1
    break
  done
  [ -n "$ran" ] || wait-arriba file $O/queue/stop --timeout 1m >/dev/null 2>&1
done
