#!/bin/sh
# takes queued runs in order of file name; at most CAP at once over all workers (3 GB each at l = 16); ends when the queue folder holds stop2
O=C:/Users/nathan/Source/out-waves56
running(){ n=0; for l in $O/lock/*/; do [ -d "$l" ] || continue; j=$(basename $l); [ $j = mutex ] && continue; tail -1 $O/logs/$j.log 2>/dev/null | grep -q '^exit' || n=$((n+1)); done; echo $n; }
while [ ! -e $O/queue/stop2 ]; do
  pick=
  if mkdir $O/lock/mutex 2>/dev/null; then
    if [ "$(running)" -lt "$(cat $O/cap)" ]; then
      for f in $O/queue/[a-z][0-9]*; do
        [ -f "$f" ] || continue
        set -- $(cat "$f")
        bg=$4
        [ -f "$bg" ] && b=$(basename "$bg" .npz) && grep -q '^exit 0' $O/logs/sample_${b%_nq*}.log || continue
        mkdir $O/lock/$1 2>/dev/null || continue
        : > $O/logs/$1.log
        pick=$f
        break
      done
    fi
    rmdir $O/lock/mutex
  fi
  if [ -n "$pick" ]; then
    set -- $(cat "$pick")
    $O/job.sh "$@"
    echo "$1 $(tail -1 $O/logs/$1.log)"
  else
    wait-arriba file $O/queue/stop2 --timeout 45s >/dev/null 2>&1
  fi
done
