#!/bin/bash
# r69_leave.sh: six traced runs at p = 0 around the end point shift ushift* of r66/c_p0_ext, three at a time (r69)
cd /home/nathan/Source/out-cutpick || exit 1
run() { scripts/r65_trace.sh "$1" s2_c_2.txt 0 "$2" 150000 --flat=1e-5 --ext=1; }
export -f run
printf '%s\n' "lo_d1e-4 0.000770811767578125" "hi_d1e-4 0.000970811767578125" "lo_d1e-5 0.000860811767578125" \
  "hi_d1e-5 0.000880811767578125" "lo_d1e-6 0.000869811767578125" "hi_d1e-6 0.000871811767578125" | xargs -P3 -L1 bash -c 'run "$0" "$1"'
echo "r69_leave done $(date -u +%H:%M)" >> r65/done.log
