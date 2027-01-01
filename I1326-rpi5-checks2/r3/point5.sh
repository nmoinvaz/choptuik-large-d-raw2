#!/bin/bash
# Each mended note command once as written and once with its control, one at a time: 2 GB, 20 min, nice 19.
# RAW and RAW2 are the copies under ../in/raw and ../in/raw2. Writes run.tsv and one log per run.
set -u
O=$(cd "$(dirname "$0")" && pwd)
I=~/Source/out-checks2/in
W=${W:-~/Worktrees/choptuik-large-d/checks2}
P=~/Source/out-checks2/venv/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMBA_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
run() {  # id, folder, script, arguments; an id already in run.tsv is not run again
  grep -q "^$1[[:space:]]" "$O/run.tsv" 2>/dev/null && return 0
  local id=$1 d=$2 t0; shift 2
  t0=$(date +%s)
  (cd "$W/$d" && ulimit -v 2000000 && nice -n 19 timeout 1200 "$P" "$@") > "$O/$id.log" 2>&1
  local e=$?
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$id" "$d" "python3 $*" $e $(($(date +%s) - t0)) "$(tail -1 "$O/$id.log" | cut -c1-200)" | tee -a "$O/run.tsv"
}
A="$I/raw/I1326-ninth-mm5/newton/low/j1/s1_D12_M17_J200_a0.1.txt"
B="$I/raw2/I1332-horizon/st/lift1231_D5.0000_M96.npz"
C="$I/raw/I1326-lowd-mm5/series/s3/states/s3_D8.5_M41_J1100.txt.gz"
E1="$I/raw/I1102-mac/in/l1kc31r1025.jsonl"
E2="$I/raw/I1102-mac/in/sol_l1kc31r1025_D10.5000.npy"
want() { [ -z "${ONLY:-}" ] || [[ $1 =~ $ONLY ]]; }
both() {  # id, control flag, folder, script, arguments
  local id=$1 m=$2; shift 2
  want "$id" || return 0
  run "$id" "$@"; run "${id}_control" "$@" "$m"
}
both axi_growth --mutate=shift solver/matter axi_growth.py check data/axi_growth.csv data/axi_growth_runs.csv
both held_fit --mutate=jet hp held_fit.py check . data/held_fit.json
both log_chain --mutate=lnc solver/inner_conv log_chain.py check "$A"
both complex_imag --mutate=coupling solver/matter complex_imag.py check ../../hp/data/states/up_D10.0000.npz
both complex_imag_dd --mutate=coupling solver/matter complex_imag_dd.py check ../../hp/data/states/up6_D30.0688.npz
both cone_match --mutate=planted solver/newmath cone_match.py check "--d5=$B"
both ball_slice --mutate=omega solver/cauchy ball_slice.py check "$C" 8.5 3
want ball_slice && run ball_slice_control_cone solver/cauchy ball_slice.py check "$C" 8.5 3 --mutate=cone
both ell_fastm --mutate=nolam solver/matter ell_fastm.py check "$E1" "$E2" 10.5 2.87
G1="$I/raw/I1102-mac/in/l1kc55F1025.jsonl"
G2="$I/raw/I1102-mac/in/sol_l1kc55F1025_D18.125000.npy"
both ell_fastdd --mutate=nolam solver/matter ell_fastdd.py check "$G1" "$G2" 18.125 1.775 --hybrid=1
