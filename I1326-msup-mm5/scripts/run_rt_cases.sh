#!/bin/bash
# rtshoot's known cases, each run's output kept for cmp: run_rt_cases.sh BIN TREE OUTDIR
BIN=$1
T=$2/solver/rt/shoot/tests
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
OUT=$3
mkdir -p "$OUT"
cd "$OUT" || exit 2
ulimit -t 14400
FINE="--kt=20 --kc=40 --ks=40 --plan_tol=1e-12"
V=--vectors=$T/d4_M32_growing.bin

run() {  # run NAME args...
    local name=$1
    shift
    local t0=$SECONDS
    "$BIN" "$@" > "$name.log" 2>&1
    local rc=$?
    echo "exit $rc" >> "$name.log"
    echo "$name: exit $rc, $((SECONDS - t0)) s" >> times.txt
}

run newton newton "$T/d4_M32.rts" newton.rts
run weak newton "$T/d4_M32.rts" weak.rts --cut=1e-1 --weak=100 $FINE
run regrid regrid "$T/d4_M32.rts" few.rts --nodes=0.15,0.4,0.7
run full newton few.rts full.rts $FINE --jac=full
run cut newton few.rts cut.rts $FINE --cut=1e-2 --weak=60
run harm16 newton few.rts harm16.rts $FINE --harm=16
run harm8 newton few.rts harm8.rts $FINE --harm=8
run f64 newton few.rts f64.rts $FINE --jac=f64
run dtn newton few.rts dtn.rts $FINE --jac=dtn
run dd newton few.rts dd.rts $FINE --jac=dd
run quad newton few.rts quad.rts $FINE --prec=q
run conv convert "$T/d4_M32.rts" w.rts --vars=W
run resid resid "$T/d4_M32.rts"
run resid_w resid w.rts
run modes modes "$T/d4_M32.rts" $V
run refine modes "$T/d4_M32.rts" $V --refine=2 --out=refine.bin
run scan modes "$T/d4_M32.rts" --scan=0.7,0.8,3
run scan_dense modes "$T/d4_M32.rts" --scan=0.7,0.8,3 --lu=dense
run walk walk walkdir "$T/d4_M32.rts" --to=3.99
echo done >> times.txt
