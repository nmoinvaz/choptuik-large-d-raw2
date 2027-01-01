#!/bin/sh
# the three control runs: controls.sh W CRATE FLOW
W=$1; C=$2; F=$3; PY=/Users/nathan/Source/venv-1326k/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd $C
for c in coefficient:coefficient coefficient:same kink:kink; do
    set_=${c%:*}; tag=${c#*:}; extra=""; [ $tag = same ] && extra="--mutate same"
    $PY controls.py --exe $W/polar_period_b3 --flow $F --work $W/r10/$tag --set $set_ $extra > $W/r10/$tag.log 2>&1
    echo "$tag exit $?"
done
echo done
