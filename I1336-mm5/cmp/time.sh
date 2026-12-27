#!/bin/bash
# time.sh IN n threads f64 [runs]: C++ DD and Rust DD alternating; wall, user+sys and peak RSS per run
cd /Users/nathan/Source/out-1336/cmp
for r in $(seq 1 ${5:-3}); do
  for b in cpp_dd rust; do
    LADDER_NUM=dd /usr/bin/time -l nice -n 10 gtimeout 900 ../bin/$b $1 t_$b.out $2 0 $3 20 1e-12 $4 > t_$b.log 2> t_$b.time
    echo "exit=$? $b $(awk '/ real /{printf "wall %.2f cpu %.2f", $1, $3+$5} /maximum resident/{printf " rss %.0f MB", $1/1048576}' t_$b.time) steps: $(awk '/^it /{print}' t_$b.log | sed -E 's/.* ([0-9.]+) s  A .*/\1/' | tr '\n' ' ')"
  done
done
