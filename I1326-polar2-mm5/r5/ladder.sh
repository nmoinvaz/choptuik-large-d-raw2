#!/bin/sh
# solution 3 from the flow start on coarse grids: ladder.sh W CRATE FLOW
W=$1; C=$2; F=$3; PY=/Users/nathan/Source/venv-1326k/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for M in 128 192 256; do
    $PY $C/start.py $F $W/r5/s3_start$M.txt --M $M --S 48 --map=0.01 > $W/r5/start$M.log 2>&1
    $PY $C/ops.py --M $M --stages 5 --map=0.01 $W/r5/m${M}_0.01.ops > /dev/null
    $W/polar_period_b2 $W/r5/m${M}_0.01.ops $W/r5/s3_start$M.txt $W/r5/s3_M$M.state --threads 3 --maxit 25 \
        --steps 16 --refine 0:8,1:4,-1:4,-2:2 --weight field > $W/r5/s3_M$M.log 2>&1
done
echo done
