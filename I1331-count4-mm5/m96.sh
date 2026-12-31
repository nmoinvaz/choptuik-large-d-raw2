#!/bin/bash
# two Newton steps on the M 96 state from a vector lifted from M 64, one tag after another
# usage: m96.sh FOLDER TAG...   (reads FOLDER/TAG.start)
cd /Users/nathan/Source/out-count4 || exit 2
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1
d=$1; shift
for t in "$@"; do
  echo "start $t $(date -u '+%F %H:%M:%S')" >> $d/status.txt
  /usr/bin/time -l -o $d/$t.rtime nice -n 10 ./in/rtl10 modes in/s4_M96.rts --vectors=$d/$t.start --refine=3 --out=$d/$t.vec > $d/$t.refine 2> $d/$t.rerr
  echo "done $t rc $? $(date -u '+%F %H:%M:%S')" >> $d/status.txt
done
