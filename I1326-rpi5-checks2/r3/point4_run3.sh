#!/bin/bash
# The chain check and the low-D selftest on raw files copied out of origin/main (fetch_chain.sh; delta_table.csv by git show).
O=$(cd "$(dirname "$0")" && pwd); W=${W:-~/Worktrees/choptuik-large-d/checks2-run}; IN=$O/../in
P=~/Source/out-checks2/venv/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LOWD_TABLE=$IN/raw/I1200-sprite/results/delta_table.csv
run() {
  local id=$1 dir=$2 t0; shift 2; t0=$(date +%s)
  (cd "$W/$dir" && ulimit -v 2000000 && nice -n 19 timeout 1200 "$P" "$@") > "$O/$id.log" 2>&1
  local e=$?
  printf '%s\t%s\t%s\t%s\t%s\n' "$id" "python3 $*" $e $(($(date +%s) - t0)) "$(tail -1 "$O/$id.log" | cut -c1-200)" | tee -a "$O/point4_run3.tsv"
}
run b3_chain_raw solver/proof b3_chain_check.py check "--raw=$IN/raw_chain"
run part2 solver/lowd_law part2.py selftest
