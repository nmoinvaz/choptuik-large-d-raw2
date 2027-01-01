#!/bin/bash
# pieces.sh START NAME pieces: the failed solve on another number of pieces, 3 threads
. /Users/nathan/Source/out-flow6/lib.sh; cd $O
run 3 solve $1 diag/$2.txt $G1 it=20 tol=1e-13 pieces=$3 > diag/$2.log 2>&1
