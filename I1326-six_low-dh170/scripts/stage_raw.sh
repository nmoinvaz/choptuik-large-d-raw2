#!/bin/bash
# copies this task's output into its folder of the raw-data repository worktree
O=/home/nathan/Source/out-six_low
F=/home/nathan/Worktrees/choptuik-large-d-raw2/six_low/I1326-six_low-dh170
mkdir -p $F/runs $F/rings $F/scripts $F/in
for r in $O/r[0-9]*/ ; do cp -ru $r $F/runs/; done
cp -ru $O/rings/. $F/rings/
cp -u $O/*.sh $O/merge_*.py $F/scripts/
cp -u $O/forecast.md $F/
cp -u $O/README_raw.md $F/README.md
cp -u $O/csv_orig/* $F/in/ 2>/dev/null
[ -f $O/REPORT.md ] && cp -u $O/REPORT.md $F/
true
cp -u $O/controls.log $O/repo_checks.log $O/table_acc2.log $F/ 2>/dev/null
cp -u $O/period_table.py $O/fill_note.py $F/scripts/ 2>/dev/null
mkdir -p $F/acc2 && cp -ru $O/acc2/. $F/acc2/ 2>/dev/null
true
