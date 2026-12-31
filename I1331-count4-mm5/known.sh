#!/bin/bash
# the known case: solution 2 at D 4.13125, M 32, on the ellipses of the method
cd /Users/nathan/Source/out-count4 || exit 2
S=s2_d4p13_M32
./ell.sh $S r1 k_A 0.2 0.37 0.65 96 & ./ell.sh $S r1 k_B 0.95 1.1 0.65 96 & ./ell.sh $S r1 k_C 2.2 1.1 0.65 80 & wait
echo "known done $(date -u '+%F %H:%M:%S')" >> r1/status.txt
