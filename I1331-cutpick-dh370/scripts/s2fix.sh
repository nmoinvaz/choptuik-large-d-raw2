#!/bin/bash
# s2fix.sh ROUND: the double-double fix of solution 2's three families, one after the other (cones from r5)
cd /home/nathan/Source/out-cutpick || exit 1
R=$1
scripts/dd1.sh $R tuned s2_b_2.txt -4.2e-7 5.8e-7 /home/nathan/Source/out-cutpick/r5/cone_s2_b_2.txt 1e-11 --maxn=90000
scripts/dd1.sh $R tuned s2_c_2.txt -8.9e-7 1.1e-7 /home/nathan/Source/out-cutpick/r5/cone_s2_c_2.txt 1e-11 --maxn=90000
scripts/dd1.sh $R tuned s2_a_2.txt -4.343e-4 -4.243e-4 /home/nathan/Source/out-cutpick/r5/cone_s2_a_2.txt 1e-11 --maxn=90000
