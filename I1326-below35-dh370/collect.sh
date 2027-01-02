#!/bin/bash
# collect.sh   one line per solved state of the task: solution, D, grid, period, seconds, Newton steps, from logs/*.log
cd /home/nathan/Source/out-below35
echo "solution,D,grid,period,seconds,steps" > results.csv
for f in logs/s[45]_*_G[1-9].log; do
  b=$(basename $f .log); s=${b:1:1}; d=$(echo $b | cut -d_ -f2); g=$(echo $b | cut -d_ -f3)
  l=$(grep "^SOLVED" $f | tail -n 1); [ -n "$l" ] || continue
  p=$(echo "$l" | awk '{print $5}'); t=$(echo "$l" | awk '{print $7}'); n=$(grep -c "^  it [0-9]" $f)
  echo "$s,$d,$g,$p,$t,$n" >> results.csv
done
