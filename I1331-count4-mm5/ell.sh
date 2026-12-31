#!/bin/bash
# one ellipse about a real rate: det M at the upper half of its points
# usage: ell.sh STATE_NAME FOLDER TAG re a b points
cd /Users/nathan/Source/out-count4 || exit 2
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1
s=$1 d=$2 t=$3
echo "start $t $s re $4 a $5 b $6 n $7 $(date -u '+%F %H:%M:%S')" >> $d/status.txt
/usr/bin/time -l -o $d/$t.time nice -n 10 ./in/rtl10 modes in/$s.rts --beyn=$4,0,$5,$6,$7,0 > $d/$t.log 2> $d/$t.err
echo "done $t rc $? $(date -u '+%F %H:%M:%S')" >> $d/status.txt
