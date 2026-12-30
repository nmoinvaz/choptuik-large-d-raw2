#!/bin/sh
# the points at 4.9 to 4.7 again on 128 harmonics, then the walk to D 4 on 128
cd /Users/nathan/Source/out-low4
./drive2.sh walk s4walk 4 4.65 4.6 4.55 4.5 4.45 4.4 4.35 4.3 4.25 4.2 4.15 4.1 4.05 4 --M=128 --order=8 --taper=32 --noise=1e-12,1e-19 --tol=1e-8 --iter=16 --threads=4 --nodes=0.048,0.165,0.28,0.385,0.49,0.595,0.7,0.8,0.91
