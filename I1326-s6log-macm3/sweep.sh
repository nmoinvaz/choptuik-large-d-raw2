#!/bin/zsh
# sweep.sh SEED D M UEND STEPS N...: diag4.py at each N, the scale u0 automatic, logs/sweep_D<D>_M<M>_N<N>_u<UEND>.log
cd "${0:A:h}" || exit 1
export RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
seed=$1 D=$2 M=$3 uend=$4 steps=$5
shift 5
for N in "$@"; do
    log=logs/sweep_D${D}_M${M}_N${N}_u${uend}.log
    caffeinate -is nice -n 8 perl -e 'alarm shift; exec @ARGV' 900 /Users/nathan/Source/venv-1328s4/bin/python -I diag4.py "$seed" "$D" "$M" "$N" "$uend" auto "$steps" > "$log" 2>&1
    echo "D $D M $M N $N uend $uend exit $?: $(sed -n 1p "$log"); $(tail -1 "$log")"
done
