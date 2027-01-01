#!/bin/bash
# The checks of .github/workflows/hp_bits.yml against its reference files: run_hp_checks.sh TREE VENV OUTDIR
REF=/Users/nathan/Source/out-msup/refbits
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PY=$2/bin/python
OUT=$3
mkdir -p "$OUT"
cd "$1/hp" || exit 2
ulimit -t 28800

run() {  # run NAME WANTED_EXIT args...
    local name=$1 want=$2
    shift 2
    local t0=$SECONDS
    "$PY" highm_check.py "$@" --threads=2 > "$OUT/$name.log" 2>&1
    echo "$name: exit $? (want $want), $((SECONDS - t0)) s" | tee -a "$OUT/exits.txt"
}

run ref 0 ref --compare=$REF/ref_md900.json --Ms=8,16,32,48,64,80,96,128
run ref_control 1 ref --compare=$REF/ref_md900.json --Ms=8,16 --resample=numpy
run scaled 0 scaled --compare=$REF/scaled_md900.json
run jets 0 jets --compare=$REF/jets_md900.json
run jets_control 1 jets --compare=$REF/jets_md900.json --mutate=kappa
run lu 0 lu --inputs=$REF/jets_md900.json --compare=$REF/lu_md900.json
run lu_control 1 lu --inputs=$REF/jets_md900.json --compare=$REF/lu_md900.json --mutate=norefine --Ms=32
echo done >> "$OUT/exits.txt"
