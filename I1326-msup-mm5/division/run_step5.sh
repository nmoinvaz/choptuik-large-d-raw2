#!/bin/bash
# the planted check and the mode matrix's check 4 on one kernel: run_step5.sh NAME SITE
O=/Users/nathan/Source/out-msup
OUT=$O/division/step5/$1
mkdir -p "$OUT"
export PYTHONPATH=$2 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=2
PY=$O/venv-new/bin/python
cd "$O/base/matter/sigma_ms" || exit 2
ulimit -t 3600
nice -n 10 "$PY" -W ignore planted.py --M 8 --threads 2 --out "$OUT/planted.json" > "$OUT/planted.log" 2>&1
echo "$1 planted exit $?"
nice -n 10 "$PY" -W ignore mode_check.py "$O/in/sm/sm_eta1_D9_M32.npz" --threads 2 --only 4 --out "$OUT/mode.json" > "$OUT/mode.log" 2>&1
echo "$1 mode exit $?"
