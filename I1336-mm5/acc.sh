#!/bin/bash
# acc.sh NAME IN n CPP NUM: CPP and the Rust build (LADDER_NUM=NUM) alternating, three runs each on 4 threads
O=/Users/nathan/Source/out-1336
P=/Users/nathan/Source/venv-1326k/bin/python
name=$1 in=$2 n=$3 cpp=$4 num=$5
mkdir -p $O/acc && cd $O/acc
for r in 1 2 3; do
  for b in cpp rust; do
    exe=$O/bin/rust; [ $b = cpp ] && exe=$O/bin/$cpp
    LADDER_NUM=$num /usr/bin/time -l nice -n 10 gtimeout 1800 $exe $in $name.$b.out $n 0 4 20 > $name.$b.$r.log 2> $name.$b.$r.time
    rc=$?
    echo "exit=$rc $name $b run $r $(date -u '+%H:%M:%S') $(awk '/ real /{printf "wall %.2f cpu %.2f", $1, $3+$5} /maximum resident/{printf " rss %.1f MB", $1/1048576}' $name.$b.$r.time) load $(sysctl -n vm.loadavg | awk '{print $2}') steps $(grep -c '^it ' $name.$b.$r.log) last: $(tail -n 1 $name.$b.$r.log | cut -c1-200)"
  done
done
echo "diff $name: $($P $O/cmp/diff.py $name.cpp.out $name.rust.out)"
