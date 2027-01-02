#!/bin/sh
# carry2.sh ROUND W J M A2LIST A NUM [FROM], with WORDS and THREADS from the environment
cd D:/Worktrees/choptuik-large-d/tailfac/solver/inner_conv
export LADDER_NUM=$7 LADDER_WORDS=${WORDS:-6,4} OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=C:/Users/nathan/Source/out-tailfac
nice -n 10 $O/venv/Scripts/python.exe -u tailfac.py chain $O/$1 $2 $3 $4 $5 --a=$6 ${8:+--from=$O/$8} --states=$O/$1/states_w$2_J$3_M$4.csv --exe=$O/target/release/ladder.exe --threads=${THREADS:-1} --dw=${DW:-1} > $O/$1/log_w$2_J$3_M$4.txt 2>&1
echo "exit $? w $2 J $3 M $4 a $6 $7 ${WORDS:-6,4} threads ${THREADS:-1} $(date -u '+%H:%M')" >> $O/$1/done.txt
