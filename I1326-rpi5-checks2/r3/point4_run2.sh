#!/bin/bash
# The two covering checks with the certificate's box and zero, as proof/A_lemmas_M.md section 10 writes them.
O=$(cd "$(dirname "$0")" && pwd); W=${W:-~/Worktrees/choptuik-large-d/checks2-run}
RAW=${RAW:-~/Source/choptuik-large-d-raw}; P=~/Source/out-checks2/venv/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P3=$(grep -m1 '^P=' "$W/proof/A_lemmas_M.md" | cut -d= -f2); P5=$(grep -m1 '^P5=' "$W/proof/A_lemmas_M.md" | cut -d= -f2)
run() {
  local id=$1 t0; shift; t0=$(date +%s)
  (cd "$W/solver/proof" && ulimit -v 2000000 && nice -n 19 timeout 1200 "$P" "$@") > "$O/$id.log" 2>&1
  local e=$?
  printf '%s\t%s\t%s\t%s\t%s\n' "$id" "python3 $*" $e $(($(date +%s) - t0)) "$(grep -E 'CHECK|FAIL' "$O/$id.log" | tail -1 | cut -c1-200)" | tee -a "$O/point4_run.tsv"
}
run cover_M3x lemma6b1_cover_M.py check --M=3 --h=1.1e-9 --tag=_cert "--x=$P3"
run cover_M5x lemma6b1_cover_M.py check --M=5 --h=1e-18 "--x=$P5" "--runsdir=$RAW/I38-macm3/lemma6b1_runs_M5_cert"
run cover_M5x_droprow lemma6b1_cover_M.py check --M=5 --h=1e-18 "--x=$P5" "--runsdir=$RAW/I38-macm3/lemma6b1_runs_M5_cert" --mutate=droprow:0
