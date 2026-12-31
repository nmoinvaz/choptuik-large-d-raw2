#!/bin/bash
# det M at rates on the line Im 0.5, where it is real: a sign change between two of them is a zero or a pole of odd order
# usage: axis.sh STATE_NAME FOLDER TAG re...
cd /Users/nathan/Source/out-count4 || exit 2
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1
s=$1 d=$2 t=$3; shift 3
echo "start $t $s $* $(date -u '+%F %H:%M:%S')" >> $d/status.txt
: > $d/$t.log
for x in "$@"; do nice -n 10 ./in/rtl10 modes in/$s.rts --beyn=$x,0.5,0,0,1,0 >> $d/$t.log 2>> $d/$t.err; done
echo "done $t rc $? $(date -u '+%F %H:%M:%S')" >> $d/status.txt
