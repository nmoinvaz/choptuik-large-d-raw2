#!/bin/bash
# the three M = 48 states, one after another, once process $1 has exited
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=D:/choptuik-scalarw-out
wait-arriba pid $1 >/dev/null
cd D:/choptuik-scalarw/solver/newmath
for D in 3.95 3.90 3.85; do
    [ -f $O/r6/m3_l2_D$D.csv ] && continue
    nice -n 10 C:/Users/nathan/Source/venv-i1274/Scripts/python.exe scalar_waves.py rates $O/in/bg400/d39b_D${D}00_M48_nq400.npz 2 --checks=0 --refine=0 --csv=$O/r6/m3_l2_D$D.csv > $O/r6/m3_l2_D$D.log 2>&1
    echo "$(date -u +%H:%M) m3_l2_D$D exit $?"
done
