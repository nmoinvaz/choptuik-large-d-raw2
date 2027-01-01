#!/bin/bash
# the three run_eta.py cases of run_sm_cases.sh on the old pins, side by side
O=/Users/nathan/Source/out-msup
export PYTHONPATH=$O/site_sm_old OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
PY=$O/venv-old/bin/python
OUT=$O/sm_old_eta
IN=$O/in/sm
mkdir -p "$OUT"
cd "$O/base/matter/sigma_ms" || exit 2
ulimit -t 7200

run() {  # run NAME threads args...
    local name=$1 n=$2
    shift 2
    local t0=$SECONDS
    RAYON_NUM_THREADS=$n "$PY" run_eta.py "$@" --out "$OUT/$name" --threads "$n" > "$OUT/$name.log" 2>&1
    echo "$name: exit $?, $((SECONDS - t0)) s" >> "$OUT/exits.txt"
}

run eta7_qd 4 --eta 7 --M 32 --from "$IN/sm_eta7_M32.npz" --qd --tag eta7_M32_qd
run eta7_seed 2 --eta 7 --M 32 --kc_seed 39 --sigdss "$IN/sigdss_sol_ref_i631_kc39_eta7_D4.0000_eta7.0000.npy" --tag eta7_M32_sigseed &
run etainf 2 --eta inf --M 32 --kc_seed 39 --sigdss "$IN/sigdss_sol_ref_i623_kc39_etainf_D4.0000_etainf.npy" --tag etainf_M32 &
wait
echo done >> "$OUT/exits.txt"
