#!/bin/bash
# table.sh: the repository's tables from the old logs and solution 6's
. /Users/nathan/Source/out-flow6/lib.sh; cd $O
cp logs/s6_*.log merged/logs/; cp sol/s6_*.txt merged/sol/
cd /Users/nathan/Worktrees/choptuik-large-d/flow6
RAYON_NUM_THREADS=${1:-2} nice -n 10 /Users/nathan/Source/venv-1326k/bin/python solver/newmath/flow_period.py table $O/merged --write --bin=$P > $O/table.out 2>&1
echo "table exit $?"
grep '^solution=6' $O/table.out | tr ' ' '\n' | grep -E '^(D|period|error|solves|pole|strength|K|largest_q2|unused_equation|moved_starts)=' | tr '\n' ' ' | sed 's/ D=/\nD=/g'; echo
git diff --stat
echo "old rows changed or removed: $(git diff -U0 -- solver/newmath/flow_period.csv solver/newmath/flow_period_solves.csv solver/newmath/flow_period_newton.csv | grep -c '^-[0-9]')"
