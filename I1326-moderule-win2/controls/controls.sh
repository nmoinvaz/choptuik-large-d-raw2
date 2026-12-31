#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd D:/choptuik-moderule
PY=C:/Users/nathan/Source/venv-i1239/Scripts/python.exe
O=D:/choptuik-moderule-out
C=$O/controls; mkdir -p $C
T=solver/newmath
M=$T/mode_rule.py
run() { name=$1; shift; "$@" > $C/$name.log 2>&1; rc=$?; printf '%s\texit %s\t%s\n' "$name" "$rc" "$(grep -E '^ *(PASS|FAIL)|is current|DIFFERS' $C/$name.log | grep -m1 -E 'FAIL|DIFFERS' || grep -E 'PASS|is current' $C/$name.log | tail -1)"; }
same() { if cmp -s $1 $2; then echo "reproduced $(basename $2)"; else echo "DIFFERS $(basename $2)"; fi; }
date -u '+start %H:%M'
run predict $PY $M predict --solutions=6,10,20,50 --out=$C/predict.csv; same $C/predict.csv $T/mode_rule_predict.csv
run score $PY $M score --pred=$T/mode_rule_predict.csv --out=$C/score.csv; same $C/score.csv $T/mode_rule_score.csv
run exact $PY $M exact --pred=$T/mode_rule_predict.csv --solutions=6,10,20 --out=$C/exact.csv; same $C/exact.csv $T/mode_rule_exact.csv
run top $PY $M top --solutions=2,3,4,6,8,10,15,20,30,50,100 --out=$C/top.csv; same $C/top.csv $T/mode_rule_top.csv
run two $PY $M two --solutions=3,10,20 --out=$C/two.csv; same $C/two.csv $T/mode_rule_two.csv
run count $PY $M count --solutions=2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20 --wind=10 --out=$C/count.csv; same $C/count.csv $T/mode_rule_count.csv
run check $PY $M check
for m in const branch sheet; do run check_$m $PY $M check --mutate=$m; done
run predict_sheet $PY $M predict --solutions=6,10,20,50 --mutate=sheet --out=$C/pred_sheet.csv
run predict_branch $PY $M predict --solutions=6,10,20,50 --mutate=branch --out=$C/pred_branch.csv
run score_branch $PY $M score --pred=$C/pred_branch.csv --mutate=branch --out=$C/score_branch.csv
run count_branch $PY $M count --solutions=3,6,20 --wind=0 --mutate=branch --out=$C/count_branch.csv
run count_sheet $PY $M count --solutions=3,6,20 --wind=0 --mutate=sheet --out=$C/count_sheet.csv
run two_sheet $PY $M two --solutions=3,10,20 --mutate=sheet --out=$C/two_sheet.csv
run modes_drop $PY $M modes $O/r1/family_5.csv --mutate=drop --out=$C/modes_drop.csv
run modes_const $PY $M modes $O/r4/family_3_const.csv --out=$C/modes_const.csv
date -u '+end %H:%M'
