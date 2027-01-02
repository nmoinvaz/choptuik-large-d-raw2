#!/bin/bash
# NAME SEEDS STEP NK KNOBS STAGES: ramp the solve at stage 6 to the size 0.117, then move the clock out
cd REPO || exit 2
n=$1
S=WORK
common="--raw=$S/dd/I1331-cascade_dd-dh610 --out=WORK/run"
export TUNE_PROCS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
py="nice -n 10 python3 -u"
$py solver/newmath/tune_three.py ramp $n --from=$2 --T=6 --to=0.117 --step=$3 --tol=5e-4 $common || exit 1
cp "WORK/run/${n}_0.117.json" "WORK/run/$n.json" || exit 1
$py solver/newmath/tune_three.py solve $n --from=$n --sol=2 --nk=$4 --shape=g0_10 --eps=0.117 --knobs=$5 --T=$6 $common
echo "chain $n done $(date -u '+%F %H:%M')"
