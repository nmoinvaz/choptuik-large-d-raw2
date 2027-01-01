#!/bin/bash
# max.sh START NAME max: the failed solve with a smaller largest Newton step, 3 threads
. /Users/nathan/Source/out-flow6/lib.sh; cd $O
run 3 solve $1 diag/$2.txt $G1 it=30 tol=1e-13 max=$3 > diag/$2.log 2>&1
