#!/bin/bash
# acc_fx.sh TAG: the D = infinity solve in C++, Rust fixed point and Rust Big<5>, one after another, three rounds, 4 threads
O=/Users/nathan/Source/out-1336
P=/Users/nathan/Source/venv-1326k/bin/python
R=/Users/nathan/Worktrees/choptuik-large-d/wip-i1336-rust/solver/inner_conv/ladder/target/release/ladder
in=$O/states/s6_inf.txt tag=$1
mkdir -p $O/$tag && cp $R $O/$tag/ladder && cd $O/$tag || exit 2
for r in 1 2 3; do
  for b in cpp fixed big; do
    exe=$O/$tag/ladder; [ $b = cpp ] && exe=$O/bin/cpp_fx
    before=$(sysctl -n vm.loadavg | awk '{print $2}')
    LADDER_NUM=$b /usr/bin/time -l nice -n 10 gtimeout 1800 $exe $in $b.out 0 0 4 20 > $b.$r.log 2> $b.$r.time
    rc=$?
    echo "exit=$rc $b run $r $(date -u '+%H:%M:%S') $(awk '/ real /{printf "wall %.2f cpu %.2f", $1, $3+$5} /maximum resident/{printf " rss %.1f MB", $1/1048576} /instructions retired/{printf " instructions %.4e", $1}' $b.$r.time) load $before to $(sysctl -n vm.loadavg | awk '{print $2}') steps $(grep -c '^it ' $b.$r.log) last: $(tail -n 1 $b.$r.log | cut -c1-200)"
  done
done
for b in fixed big; do echo "diff cpp $b: $($P $O/cmp/diff.py cpp.out $b.out)"; cmp -s cpp.out $b.out && echo "cpp $b: same bytes" || echo "cpp $b: bytes differ"; done
echo "done=1"
