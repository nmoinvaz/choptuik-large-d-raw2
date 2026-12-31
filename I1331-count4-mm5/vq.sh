#!/bin/bash
# vec.sh on each line "tag re im radius" of a queue file: vq.sh STATE_NAME FOLDER QUEUE
cd /Users/nathan/Source/out-count4 || exit 2
while read -r t x y r; do ./vec.sh $1 $2 $t $x $y $r 6 2 < /dev/null; done < "$3"
echo "queue done $3 $(date -u '+%F %H:%M:%S')" >> $2/status.txt
