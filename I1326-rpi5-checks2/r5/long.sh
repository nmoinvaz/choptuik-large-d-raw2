#!/bin/bash
# hp/solution_sheets.py check without the table runner's 300 s limit.
O=$(cd "$(dirname "$0")" && pwd); W=${W:-~/Worktrees/choptuik-large-d/checks2-run}
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$W" || exit 2
t0=$(date +%s); (ulimit -v 2000000; nice -n 19 timeout 1200 ~/Source/out-checks2/venv/bin/python hp/solution_sheets.py check) > "$O/solution_sheets.log" 2>&1
e=$?; printf 'solution_sheets\thp/solution_sheets.py check\t%s\t%s\t%s\n' $e $(($(date +%s) - t0)) "$(tail -1 "$O/solution_sheets.log" | cut -c1-200)" > "$O/long.tsv"
