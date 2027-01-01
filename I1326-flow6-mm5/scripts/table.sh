#!/bin/bash
# table.sh: the repository's tables from the old logs and solution 6's
. /Users/nathan/Source/out-flow6/lib.sh; cd $O
bash s4merge.sh
cp logs/s6_*.log merged/logs/; cp sol/s6_*.txt merged/sol/
# D 5 rests on the second and third grids, as D 4.5 and 4 do; its first-grid solves stay out
mkdir -p void_D5_G1; mv merged/logs/s6_5_G1_*.log void_D5_G1/
cd /Users/nathan/Worktrees/choptuik-large-d/flow6
RAYON_NUM_THREADS=${1:-2} nice -n 10 /Users/nathan/Source/venv-1326k/bin/python solver/newmath/flow_period.py table $O/merged --write --bin=$P > $O/table.out 2>&1
echo "table exit $?"
grep -E '^solution=[46]' $O/table.out | tr ' ' '\n' | grep -E '^(solution|D|period|error|solves|pole|strength|K|largest_q2|unused_equation|moved_starts)=' | tr '\n' ' ' | sed 's/ solution=/\nsolution=/g'; echo
git diff --stat
echo "old rows changed or removed: $(git diff -U0 -- solver/newmath/flow_period.csv solver/newmath/flow_period_solves.csv solver/newmath/flow_period_newton.csv | grep -c '^-[0-9]')"
