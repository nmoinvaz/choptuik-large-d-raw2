#!/bin/bash
# cmp.sh: the two builds on the stored states of solution 5 at D 6.6, 6.25 and 6: resid, svals (residual and lowest five
# singular values in full) and one noise-ladder solve from a start with the period moved by +0.001 through mu alone. At D 6.6 the unchanged
# program (bin/rtl10) solves the same start too.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=12
O=/Users/nathan/Source/out-s5walk
M=$O/mm
PY=/Users/nathan/Source/venv-1336dd/bin/python
SOLVE=(--kc=256 --ks=320 --weak=288 --tau_c=1e-9 --curve=1e-14 --cut=1.5e-2 --sweeps=4 --fast=1 --full=0 --accept=1e-6 --iter=8 --noise=1e-12 --pass=3e-5 --tol=3e-6 --prior=1e-6)
mkdir -p $M/run/fast $M/run/exact $M/run/rtl10
cd $O || exit 2
for D in 6.6 6.25 6; do
    $PY $M/shift.py pool/$D.rts $M/run/start_$D.rts 0.001
done

solve() { # NAME EXE D
    local out=$M/run/$1
    /usr/bin/time -p -o $out/$3.time nice -n 10 gtimeout 3600 $2 newton $M/run/start_$3.rts $out/$3.rts "${SOLVE[@]}" > $out/$3.log 2>&1
    echo "exit $?" >> $out/$3.log
    echo "CMP solve $1 D $3 $(date -u +%H:%M) $(grep -E '^(SOLVED|NOT SOLVED)' $out/$3.log | cut -c1-120)"
}

for D in 6.6 6.25 6; do
    for b in fast:target-fast exact:target-exactsum; do
        n=${b%:*}
        exe=$M/${b#*:}/release/rtshoot
        nice -n 10 gtimeout 1800 $exe resid pool/$D.rts > $M/run/$n/$D.resid 2>&1
        echo "exit $?" >> $M/run/$n/$D.resid
        /usr/bin/time -p -o $M/run/$n/$D.svals.time nice -n 10 gtimeout 3600 $exe svals pool/$D.rts --kc=256 --ks=320 --weak=5 --sweeps=4 > $M/run/$n/$D.svals 2>&1
        echo "exit $?" >> $M/run/$n/$D.svals
        echo "CMP svals $n D $D $(date -u +%H:%M)"
        solve $n $exe $D
    done
    [ $D = 6.6 ] && solve rtl10 $O/bin/rtl10 $D
done
echo CMP DONE
