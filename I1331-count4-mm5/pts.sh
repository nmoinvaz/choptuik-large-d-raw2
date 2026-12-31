#!/bin/bash
# det M at single rates, one "re im" a line of the file: pts.sh STATE_NAME FOLDER TAG FILE
cd /Users/nathan/Source/out-count4 || exit 2
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1
s=$1 d=$2 t=$3 f=$4
echo "start $t $(date -u '+%F %H:%M:%S')" >> $d/status.txt
while read -r x y; do nice -n 10 ./in/rtl10 modes in/$s.rts --beyn=$x,$y,0,0,1,0 < /dev/null >> $d/$t.log 2>> $d/$t.err; done < "$f"
echo "done $t rc $? $(date -u '+%F %H:%M:%S')" >> $d/status.txt
