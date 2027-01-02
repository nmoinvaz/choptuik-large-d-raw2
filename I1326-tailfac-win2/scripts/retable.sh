#!/bin/sh
# the table, the series and the forecast from the reading files kept so far
cd D:/Worktrees/choptuik-large-d/tailfac/solver/inner_conv
O=C:/Users/nathan/Source/out-tailfac
for f in $O/r17/read_*.csv $O/r18/read_*.csv $O/r19/read_*.csv $O/r20/read_*.csv $O/r21/read_*.csv $O/r22/read_*.csv $O/r23/read_*.csv $O/r27/read_*.csv $O/r28/read_w6*.csv $O/r28/read_w9*.csv $O/r29/read_*.csv $O/r30/read_*.csv $O/r31/read_*.csv $O/r37/read_*.csv $O/r47/read_*.csv $O/r48/read_*.csv $O/r49/read_*.csv $O/r5*/read_*.csv $O/w*/read_*.csv $O/r46/read_*.csv $O/r43/read_*.csv $O/r41/read_*.csv $O/r40/read_*.csv $O/r39/read_*.csv $O/r38/read_*.csv $O/r36/read_*.csv $O/r35/read_*.csv $O/r34/read_*.csv $O/r26/read_*.csv $O/r25/read_*.csv $O/r24/read_*.csv; do
  [ -f "$f" ] && cp "$f" "$O/readings/$(basename $(dirname $f))_$(basename $f)"
done
$O/venv/Scripts/python.exe tailfac.py family $(ls $O/r*/states*.csv $O/w*/states*.csv 2>/dev/null) $(ls $O/q/*/states*.csv 2>/dev/null) > $O/family.txt
$O/venv/Scripts/python.exe tailfac.py table --md=D:/choptuik-lowd28/venv/Lib/site-packages $O/readings/*.csv $(ls $O/q/*/read_*.csv 2>/dev/null) > $O/table.txt
