#!/bin/bash
# back.sh CODE SCHED_PID, from the folder that holds r2/ and dir/: after sched.py ends, the return test at one row of each
# solution, one at a time.
code=$1
export PYTHONPATH=$HOME/Source/md-107a-site RAYON_NUM_THREADS=6 OMP_NUM_THREADS=6 OPENBLAS_NUM_THREADS=6
wait-arriba pid "$2" --timeout 3h >/dev/null || exit 1
ulimit -t 43200
for row in 4_5.75 6_9.7 8_16.2; do
    read -r _ _ _ _ _ _ _ _ _ state _ < "r2/base/$row"
    echo "$(date -u '+%F %T') start $row from $(basename "$state")"
    caffeinate -is /usr/bin/time -l nice -n 10 "$HOME/Source/venv-1328s4/bin/python" -u "$(dirname "$0")/back.py" "$code" "$state" dir/back r2/back_points.jsonl 2>&1
    echo "$(date -u '+%F %T') end $row rc $?"
done
echo "$(date -u '+%F %T') BACK DONE"
