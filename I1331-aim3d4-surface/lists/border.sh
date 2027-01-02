#!/bin/sh
# border.sh LIST: one border per line of LIST (NAME REFS OPTIONS...), at most $PAR at a time, logs in logs/NAME.log
export PYTHONUTF8=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /c/Users/nathan/Source/out-aim3d4 || exit 1
mkdir -p logs runs
T=C:/Users/nathan/Worktrees/choptuik-large-d/wip-i1331-aim3d4/solver/matter/aim_three_d4.py
export T
xargs -P "${PAR:-6}" -L 1 sh -c '
    name=$0; refs=$1; shift
    nice -n 10 /c/Users/nathan/Source/venv-i1326u/Scripts/python.exe -u -B "$T" border --refs="$refs" --name="$name" --out=runs "$@" > "logs/$name.log" 2>&1
    echo "$(date -u +%H:%M) $name exit $?"
' < "$1"
