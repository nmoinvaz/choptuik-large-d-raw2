#!/bin/sh
# the residual of solution 3's flow start on several grids and maps, with no Newton step: starts.sh W CRATE FLOW
W=$1; C=$2; F=$3; PY=/Users/nathan/Source/venv-1326k/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for g in 256_0.001 320_0.001 384_0.001 384_0.003 448_0.003; do
    M=${g%_*}; B=${g#*_}
    $PY $C/start.py $F $W/r6/s3_start$g.txt --M $M --S 48 --map=$B > $W/r6/start$g.log 2>&1
    $PY $C/ops.py --M $M --stages 5 --map=$B $W/r6/m$g.ops > /dev/null
    $W/polar_period_b2 $W/r6/m$g.ops $W/r6/s3_start$g.txt $W/r6/s3_$g.state --threads 3 --maxit 0 \
        --steps 16 --refine 0:8,1:4,-1:4,-2:2 --weight field > $W/r6/s3_$g.log 2>&1
    echo "$g $(tail -1 $W/r6/s3_$g.log)"
done
echo done
