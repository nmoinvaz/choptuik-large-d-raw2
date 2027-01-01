#!/bin/bash
# sigmams's known cases on the build of TAG: run_sm_cases.sh TREE VENV TAG
O=/Users/nathan/Source/out-msup
export PYTHONPATH=$O/site_sm_$3 OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2 VECLIB_MAXIMUM_THREADS=2 RAYON_NUM_THREADS=2
PY=$2/bin/python
OUT=$O/sm_$3
IN=$O/in/sm
mkdir -p "$OUT"
cd "$1/matter/sigma_ms" || exit 2
ulimit -t 28800

run() {  # run NAME WANTED_EXIT script args...
    local name=$1 want=$2
    shift 2
    local t0=$SECONDS
    "$PY" "$@" > "$OUT/$name.log" 2>&1
    echo "$name: exit $? (want $want), $((SECONDS - t0)) s" >> "$OUT/exits.txt"
}

run planted 0 planted.py --M 8 --threads 2 --out "$OUT/planted.json"
for m in gamma sigma_h dropcol qd_state; do
    run planted_$m 1 planted.py --M 8 --threads 2 --mutate $m --out "$OUT/planted_$m.json"
done
run band 0 planted_band.py --threads 2 --out "$OUT/band.json"
for m in noband easy root gamma; do
    run band_$m 1 planted_band.py --threads 2 --mutate $m --out "$OUT/band_$m.json"
done
run mode 0 mode_check.py "$IN/sm_eta1_D9_M32.npz" --threads 2 --out "$OUT/mode.json"
for m in sigma_h real_solve vtau rate_horizon rate_lu rate_centre rate_steps; do
    run mode_$m 1 mode_check.py "$IN/sm_eta1_D9_M32.npz" --threads 2 --mutate $m --out "$OUT/mode_$m.json"
done
run eta7_seed 0 run_eta.py --eta 7 --M 32 --kc_seed 39 --sigdss "$IN/sigdss_sol_ref_i631_kc39_eta7_D4.0000_eta7.0000.npy" \
    --out "$OUT/eta7_seed" --tag eta7_M32_sigseed --threads 2
run eta7_qd 0 run_eta.py --eta 7 --M 32 --from "$IN/sm_eta7_M32.npz" --qd --out "$OUT/eta7_qd" --tag eta7_M32_qd --threads 2
run etainf 0 run_eta.py --eta inf --M 32 --kc_seed 39 --sigdss "$IN/sigdss_sol_ref_i623_kc39_etainf_D4.0000_etainf.npy" \
    --out "$OUT/etainf" --tag etainf_M32 --threads 2
echo done >> "$OUT/exits.txt"
