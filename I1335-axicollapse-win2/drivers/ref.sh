#!/bin/sh
# usage: ref.sh BIN OUTDIR
X=$1; O=$2; mkdir -p $O
t0=$(date +%s%3N); $X run --nl 1 --p 0.2398 --per 60 --maxsteps 20000 > $O/run1.txt; t1=$(date +%s%3N)
$X run --nl 3 --m 5 --eps 0.5 --p 0.245 --per 60 --maxsteps 8000 > $O/run3.txt; t2=$(date +%s%3N)
$X run --n 1.9 --nl 3 --m 5 --eps 0.1 --p 0.2 --per 60 --maxsteps 8000 > $O/run19.txt; t3=$(date +%s%3N)
$X mms --n 1.8 --nl 5 --m 8 --nr 160 --eps 0.1 --amp 0.2 > $O/mms.txt
echo "ms nl1 $((t1-t0)) nl3 $((t2-t1)) n1.9 $((t3-t2))"
