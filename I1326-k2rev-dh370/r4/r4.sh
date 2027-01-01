#!/bin/bash
# round r4 of k2rev: every command, plain and with its mutations; exit codes go to the logs
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Worktrees/choptuik-large-d/k2rev/solver/rt
PY=/home/nathan/Source/venv-exb/bin/python
O=/home/nathan/Source/out-k2rev/r4
run() { name=$1; shift; nice -n 10 $PY k2_review.py "$@" --out $O > $O/$name.log 2>&1; echo "exit $?" >> $O/$name.log; }
run toy toy
for m in dropc dropd signc dropb noj; do run toy_$m toy --mutate=$m; done
run tube tube --groups 140,280
for m in bigball prof99; do run tube_$m tube --groups 140,280 --mutate=$m; done
run factors factors
for m in bigS noT nomargin no277; do run factors_$m factors --mutate=$m; done
run lout lout --groups 280 --group 274
run lout_inward lout --groups 280 --group 274 --mutate=inward
run lcarry_once lcarry --groups 280 --group 274 --per 10 --mutate=once
run lcarry_280 lcarry --groups 280 --group -1 --per 10,20
run lcarry_140 lcarry --groups 140 --group -1 --per 10,20
run lcarry_g274 lcarry --groups 280 --group 274 --per 6,10,20,40,80
echo done > $O/DONE
