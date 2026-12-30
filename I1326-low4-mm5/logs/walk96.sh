#!/bin/sh
cd /Users/nathan/Source/out-low4
ulimit -t 7200
./drive2.sh walk s4walk 4 4.65 4.5 4.35 4.2 4.1 4 --M=96 --order=6 --taper=32 --noise=1e-12,1e-19 --tol=1e-8 --iter=16 --threads=2
echo "walk96 exit $?"
