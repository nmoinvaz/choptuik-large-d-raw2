#!/bin/sh
cd /Users/nathan/Source/out-low4
ulimit -t 7200
./drive2.sh fine s4walk 4 4.65 4.5 4.35 4.2 4.1 4 --threads=2 --iter=10 --noise=1e-12,1e-19 --tol=1e-8 --wait=3600
echo "fine128 exit $?"
