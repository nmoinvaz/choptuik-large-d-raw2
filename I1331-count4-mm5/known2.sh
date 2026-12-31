#!/bin/bash
cd /Users/nathan/Source/out-count4 || exit 2
S=s2_d4p13_M32
./ell.sh $S r1 k_L 0.375 0.428 0.8 406 & ./ell.sh $S r1 k_M 1.165 0.645 0.75 64 & wait
echo "known2 done $(date -u '+%F %H:%M:%S')" >> r1/status.txt
