#!/bin/bash
# run.sh NAME SECONDS log_colloc.py arguments...
RAW=$(cd "$(dirname "$0")" && pwd)
CODE=/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-s6-log
PY=/Users/nathan/Source/venv-1328s4/bin/python
name=$1
limit=$2
shift 2
export RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
mkdir -p "$RAW/st" "$RAW/logs"
log="$RAW/logs/$name.log"
cd "$RAW" || exit 2
echo "$(date -u '+%Y-%m-%d %H:%M') log_colloc.py $*" >> "$log"
caffeinate -is nice -n 8 perl -e 'alarm shift; exec @ARGV' "$limit" "$PY" -I "$CODE/solver/inner_conv/log_colloc.py" "$@" >> "$log" 2>&1
code=$?
echo "exit $code $(date -u '+%Y-%m-%d %H:%M')" >> "$log"
exit $code
