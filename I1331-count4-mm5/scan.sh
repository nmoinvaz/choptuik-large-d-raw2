#!/bin/bash
# the sign of det M at real rates: scan.sh STATE FOLDER TAG lo hi n
cd /Users/nathan/Source/out-count4 || exit 2
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1
echo "start $3 $1 scan $4..$5 n $6 $(date -u '+%F %H:%M:%S')" >> $2/status.txt
/usr/bin/time -l -o $2/$3.time nice -n 10 ./in/rtl10 modes in/$1.rts --scan=$4,$5,$6 > $2/$3.log 2> $2/$3.err
echo "done $3 rc $? $(date -u '+%F %H:%M:%S')" >> $2/status.txt
