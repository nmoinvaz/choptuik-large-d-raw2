#!/bin/sh
# count.sh ROUNDS PROGRAM...: D = inf on one thread, the programs by turns; user seconds, instructions, cycles and whether the bytes are C++'s
cd /Users/nathan/Source/out-1336 || exit 1
n=$1
shift
i=0
while [ $i -lt "$n" ]; do
    for p in "$@"; do
        o=$(LADDER_NUM=fixed /usr/bin/time -l nice -n 10 "$p" states/s6_inf.txt fx/t.count.out 0 0 1 20 1e-25 2>&1)
        same=$(cmp -s fx/t.count.out fx/s6_inf.cpp.out && echo same || echo DIFFERENT)
        printf '%s\n' "$o" | awk -v p="${p##*/}" -v s="$same" '/ real /{u=$3} /instructions retired/{i=$1} /cycles elapsed/{c=$1} END{printf "%-12s user %s instr %.4g cycles %.4g %s\n", p, u, i, c, s}'
    done
    i=$((i + 1))
done
uptime
