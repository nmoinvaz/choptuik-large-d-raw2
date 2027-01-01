#!/bin/sh
# queue.sh WAITLOG JOBS: start after WAITLOG has its end line, then run each line of JOBS in turn
cd /Users/nathan/Source/out-sph4/r1 || exit 2
/Users/nathan/.local/bin/wait-arriba log "$1" -p ' end$' --existing >/dev/null 2>&1 || exit 1
BG=$PWD/bg512/I1326-whole-d-dh170_at_s2_D4_M96_nq800.npz
while read -r kind tag l rest; do
  if [ "$kind" = sw ]; then ./run_sw.sh $tag $BG $l $rest > $tag.log 2>&1 < /dev/null
  else ./run_vt.sh $tag $BG $l $rest > $tag.log 2>&1 < /dev/null; fi
done < "$2"
date -u '+%Y-%m-%d %H:%M:%S end'
