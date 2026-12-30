#!/bin/sh
# first program (scalar_waves.py of wip/i1335-scalarw) on l = 3, 4 at the holes: one process, one thread
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
O=D:/choptuik-edges-out/holes1
cd D:/choptuik-edges-out/first_prog/solver/newmath || exit 1
for D in 6.0000 5.0000 4.5000 5.5000 4.2500 4.7500 5.2500 5.7500; do
    S=D:/choptuik-edges-out/in/holes/lift1231_D${D}_M96.npz
    B=$O/bg/lift1231_D${D}_M96_nq160.npz
    echo "$(date -u +%H:%M) sample $D"
    [ -f "$B" ] || nice -n 10 $P light_rays.py sample $S --out=$O/bg --Nq=160 --refine=20 || { echo "FAIL sample $D"; continue; }
    for L in 3 4; do
        echo "$(date -u +%H:%M) rates $D l $L"
        case $D in 5.5000|5.7500|6.0000) R=--refine=0 ;; *) R= ;; esac
        nice -n 10 $P scalar_waves.py rates $B $L $R --csv=$O/csv/l${L}_D${D}.csv > $O/l${L}_D${D}.log 2>&1
        echo "$(date -u +%H:%M) rates $D l $L exit $?"
    done
done
