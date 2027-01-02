#!/bin/bash
# NAME NK KNOBS PROCS STAGES: solve at a tiny size of the shape, ramp it to 0.0585, then move the clock out
cd REPO || exit 2
n=$1
common="--raw=WORK/dd/I1331-cascade_dd-dh610 --out=WORK/run"
export TUNE_PROCS=$4 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
py="nice -n 10 python3 -u WORK/verbose2.py"
$py solve ${n}_s --sol=2 --nk=$2 --shape=g0_10 --eps=0.005 --knobs=$3 --T=1,6 $common || exit 1
$py ramp $n --from=${n}_s --T=6 --to=0.0585 --step=0.005 --tol=5e-4 $common || exit 1
cp WORK/run/${n}_0.0585.json WORK/run/$n.json
$py solve $n --from=$n --sol=2 --nk=$2 --shape=g0_10 --eps=0.0585 --knobs=$3 --T=$5 $common
echo "chain $n done $(date -u '+%F %H:%M')"
