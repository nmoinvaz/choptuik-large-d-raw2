#!/bin/bash
# r69_leave2.sh: traced runs at p = 0 at more distances from ushift* of r66/c_p0_ext, three at a time (r69)
cd /home/nathan/Source/out-cutpick || exit 1
run() { scripts/r65_trace.sh "$1" s2_c_2.txt 0 "$2" 150000 --flat=1e-5 --ext=1; }
export -f run
python3 - <<'P' | xargs -P3 -L1 bash -c 'run "$0" "$1"'
from decimal import Decimal as D
um = D(open("r66/ushift_star_c.txt").read().strip())
for d in ("3e-5", "3e-6", "3e-7"):
    print(f"lo_d{d}", um - D(d))
    print(f"hi_d{d}", um + D(d))
P
echo "r69_leave2 done $(date -u +%H:%M)" >> r65/done.log
