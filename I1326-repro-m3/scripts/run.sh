#!/bin/sh
# usage: run.sh name solution N args...
name=$1; k=$2; N=$3; shift 3
R=/Users/nathan/Source/out-repro/run; I=/Users/nathan/Source/out-repro/in
cd /Users/nathan/Worktrees/choptuik-large-d/repro
nice -n 10 /Users/nathan/Source/venv-repro/bin/python -u solver/newmath/restart_harmonics.py solve $k --N=$N "$@" --state=$R/$name.npz --solver=$I/expert --data=$I/solution_harmonics.csv > $R/$name.log 2>&1
echo "$name exit $?" >> $R/done.txt
