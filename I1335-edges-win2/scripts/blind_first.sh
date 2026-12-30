#!/bin/sh
# first program on a shape it was never run on: blind_first.sh L D, one process, one thread
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
O=D:/choptuik-edges-out/blind1
L=$1 D=$2
cd D:/choptuik-edges-out/first_prog/solver/newmath || exit 1
echo "$(date -u +%H:%M) rates $D l $L"
nice -n 10 $P scalar_waves.py rates D:/choptuik-scalarw-out/in/bg400/lift1231_D${D}_M256_nq400.npz $L --checks=0 --refine=0 $3 --csv=$O/l${L}_D${D}.csv > $O/l${L}_D${D}.log 2>&1
echo "$(date -u +%H:%M) rates $D l $L exit $?"
