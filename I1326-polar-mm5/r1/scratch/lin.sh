#!/bin/sh
# linear-solve accuracy and smallest singular values: solution 2 (converged) and the failed solution 3 iterate
cd /Users/nathan/Source/out-second5/r1/scratch
POLAR_LINEAR=1 nice -n 10 ../../polar_r ../m224_0.01.txt ../s2_224.state junk.state --steps 16 --refine '0:8,1:4,-1:4,-2:2' --threads 4 --maxit 0 > lin_s2.log 2>&1
POLAR_LINEAR=1 nice -n 10 ../../polar_r ../m448_0.01.txt ../s3r_448.state junk.state --steps 16 --refine '0:8,1:4,-1:4,-2:2' --threads 4 --maxit 0 > lin_s3.log 2>&1
echo done >> lin_s3.log
