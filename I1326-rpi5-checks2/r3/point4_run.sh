#!/bin/bash
# Three of the point 4 locations confirmed by running the check with the input where point4.tsv says it is.
O=$(cd "$(dirname "$0")" && pwd); W=${W:-~/Worktrees/choptuik-large-d/checks2-run}
RAW=${RAW:-~/Source/choptuik-large-d-raw}; P=~/Source/out-checks2/venv/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
run() {
  local id=$1 t0; shift; t0=$(date +%s)
  (cd "$W/solver/proof" && ulimit -v 2000000 && nice -n 19 timeout 1200 "$P" "$@") > "$O/$id.log" 2>&1
  local e=$?
  printf '%s\t%s\t%s\t%s\t%s\n' "$id" "python3 $*" $e $(($(date +%s) - t0)) "$(tail -1 "$O/$id.log" | cut -c1-200)" | tee -a "$O/point4_run.tsv"
}
run cover_M3 lemma6b1_cover_M.py check --M=3 --tag=_cert
run cover_M5 lemma6b1_cover_M.py check --tag=_cert "--runsdir=$RAW/I38-macm3/lemma6b1_runs_M5_cert"
run b3_chain b3_chain_check.py check "--raw=$RAW"
