#!/bin/bash
# zeros less poles in a rectangle: box.sh STATE_NAME FOLDER TAG re0,re1,im0,im1
cd /Users/nathan/Source/out-count4 || exit 2
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1
s=$1 d=$2 t=$3
echo "start $t $s $4 $(date -u '+%F %H:%M:%S')" >> $d/status.txt
/usr/bin/time -l -o $d/$t.time nice -n 10 ./in/rtl10 modes in/$s.rts --box=$4 > $d/$t.log 2> $d/$t.err
echo "done $t rc $? $(date -u '+%F %H:%M:%S')" >> $d/status.txt
