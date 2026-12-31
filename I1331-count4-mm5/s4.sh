#!/bin/bash
# solution 4: s4.sh STATE FOLDER QUEUE; runs the lines "tag re a b points" of QUEUE one at a time
cd /Users/nathan/Source/out-count4 || exit 2
s=$1 d=$2 q=$3 k=1
while p=$(sed -n ${k}p $q); [ -n "$p" ]; do ./ell.sh $s $d $p; k=$((k + 1)); done
echo "queue done $q $(date -u '+%F %H:%M:%S')" >> $d/status.txt
