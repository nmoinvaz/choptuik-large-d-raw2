#!/bin/bash
# The closing checks, from the root of the worktree; one line each in final.tsv.
O=$(cd "$(dirname "$0")" && pwd); P=/home/nathan/Source/out-checks2/venv/bin/python
cd /home/nathan/Worktrees/choptuik-large-d/checks3 || exit 2
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
: > "$O/final.tsv"
run() {
  local id=$1 dir=$2; shift 2
  (cd "$dir" && ulimit -v 2000000 && nice -n 19 timeout 900 "$P" "$@") > "$O/$id.log" 2>&1
  local e=$?; printf '%s\t%s\t%s\t%s\n' "$id" "$*" $e "$(tail -1 "$O/$id.log" | cut -c1-200)" | tee -a "$O/final.tsv"
}
run index_write . make_doc_index.py write
run wrap . wrap_prose.py --since origin/main
run lint . proof_status_lint.py
run links . check_links.py
run index . make_doc_index.py check
run la_sites solver/proof check_la_sites.py
run csv_makers . check_csv_makers.py
run relations . relations.py check
run numbers . check_numbers.py
run numbers_selftest . check_numbers.py --selftest
run commands_selftest . check_commands.py selftest
run commands_noinline . check_commands.py selftest --mutate=noinline
git status --short
