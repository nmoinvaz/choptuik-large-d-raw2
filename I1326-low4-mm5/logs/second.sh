#!/bin/sh
# the two second values of a point, from its 128 state: 96 harmonics, and 96 on other nodes
# second.sh D FROM
cd /Users/nathan/Source/out-low4
ulimit -t 7200
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=/Users/nathan/Source/venv-1326k/bin/python
nice -n 10 $P polish.py $1 $2 coarse96 96 0.06,0.17,0.28,0.385,0.49,0.595,0.7,0.8,0.9 3 walk
echo "coarse exit $?"
nice -n 10 $P polish.py $1 $2 nodes96 96 0.05,0.14,0.24,0.34,0.44,0.54,0.64,0.74,0.84,0.92 3 nodes
echo "nodes exit $?"
