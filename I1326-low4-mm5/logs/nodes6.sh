#!/bin/sh
# second node settings, 96 harmonics, 1 thread
cd /Users/nathan/Source/out-low4
./drive2.sh nodes s4walk 4 4.8 --up=-1 --noise=1e-12,1e-19 --tol=1e-8 --iter=10 --threads=1
./drive2.sh nodes s4walk 4 5.18 5 5.28 --noise=1e-12,1e-19 --tol=1e-7 --iter=10 --threads=1
