#!/bin/bash
# svals.sh STATE OUT.txt THREADS [N]: the N smallest singular values of a state's Jacobian, to place the cut.
set -u
export RAYON_NUM_THREADS=$3 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -t $(($3 * 3600))
nice -n 10 /Users/nathan/Source/out-s5walk/bin/rtl10 svals "$1" --weak="${4:-300}" > "$2" 2>&1
echo "exit $?" >> "$2"
