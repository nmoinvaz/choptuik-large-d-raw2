#!/bin/bash
# fetch the records, merge the tests, write both tables and the solves
S=$HOME/Worktrees/choptuik-large-d/lowd-math-scratch; W=$HOME/Worktrees/choptuik-large-d/wip-i1326-lowd-math; P=$HOME/Source/venv-md9/bin/python; T=$W/solver/inner_conv
cd $S/pts || exit 1
scp -q -o BatchMode=yes "macmini-m5-pro:Source/out-1326math/st/*.jsonl" mm5/; scp -q -o BatchMode=yes "dh370-fedora:Source/out-1326math/recipe/st/*.jsonl" dh/
touch mm5/f11.jsonl mm5/f6.jsonl
$P $T/log_colloc.py steps st6_dh_points.jsonl dhst/f6.jsonl dh/m6.jsonl > /dev/null
$P $T/log_colloc.py steps st6_mm_points.jsonl mm5/r6.jsonl dh/m6.jsonl mm5/f6.jsonl > /dev/null
$P $T/log_colloc.py steps st7_points.jsonl mm5/x7.jsonl > /dev/null
$P $T/log_colloc.py steps st8_points.jsonl dh/x8.jsonl > /dev/null
$P $T/log_colloc.py steps st9_points.jsonl mm5/x9.jsonl > /dev/null
(grep 2x56 mm5/q10.jsonl; grep -v 2x56 mm5/q10.jsonl) > q10_order.jsonl; $P $T/log_colloc.py steps st10_points.jsonl q10_order.jsonl > /dev/null
$P $T/log_colloc.py steps st11_points.jsonl mm5/f11.jsonl > /dev/null
$P $S/mkrows.py . && $P $T/log_colloc.py rows $W/hp/data/points_log_s4.csv 4:mm5:p4_mm5.jsonl
$P $T/log_colloc.py rows $W/hp/data/points_log_s6_s11.csv $(for k in 6 7 8 9 10; do for m in mm5 dh370; do echo $k:$m:p${k}_$m.jsonl; done; done)
for k in 7:mm5:mm5/x7 9:mm5:mm5/x9 9:mm5:mm5/x9 10:mm5:mm5/x10 10:mm5:mm5/q10 11:mm5:mm5/f11 6:mm5:mm5/r6 6:mm5:mm5/f6 6:mm5:mm5/e6x 8:mm5:mm5/x8 4:mm5:mm5/p4 6:dh370:dh/m6 8:dh370:dh/x8; do [ -f ${k##*:}.jsonl ] && $P $T/log_colloc_forecast.py collect $W/hp/data/log_chain_solves.csv --add $k.jsonl; done | tail -1
cut -d, -f1-9,20,22-25 $W/hp/data/points_log_s6_s11.csv
