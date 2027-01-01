#!/usr/bin/env bash
# full forms of commands the first run could not use as quoted; one line of results.tsv each: folder, command, exit, seconds, last line
cd /home/nathan/Worktrees/choptuik-large-d/checks-run2 || exit 1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 MPLBACKEND=Agg
P=/home/nathan/Source/out-checks/venv/bin/python
OUT=/home/nathan/Source/out-checks/r1/reruns
mkdir -p $OUT
run() {
  d=$1; shift; n=$(($(ls $OUT/*.log 2>/dev/null | wc -l) + 1)); t0=$(date +%s)
  (cd "$d" && ulimit -t 300 && ulimit -v 2500000 && taskset -c 2 nice -n 19 $P "$@") > $OUT/$n.log 2>&1
  e=$?; printf '%s\t%s\t%s\t%s\t%s\n' "$d" "python3 $*" $e $(($(date +%s) - t0)) "$(tail -1 $OUT/$n.log | cut -c1-200)" | tee -a $OUT/results.tsv
  git status --porcelain --ignored | sed 's/^/    changed: /'
}
"$@"
