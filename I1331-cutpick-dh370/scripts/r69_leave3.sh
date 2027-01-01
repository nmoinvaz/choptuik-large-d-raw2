#!/bin/bash
# r69_leave3.sh CENTER: traced runs at p = 0 at distances 1e-8 to 1e-7 from CENTER (ushift* of r66/c_p0_ext2), three at a time (r69)
cd /home/nathan/Source/out-cutpick || exit 1
run() { scripts/r65_trace.sh "$1" s2_c_2.txt 0 "$2" 150000 --flat=1e-5 --ext=1; }
export -f run
python3 - "$1" <<'P' | xargs -P3 -L1 bash -c 'run "$0" "$1"'
import sys
from decimal import Decimal as D
um = D(sys.argv[1])
for d in ("1e-8", "1e-7", "3e-8"):
    print(f"lo_d{d}", um - D(d))
    print(f"hi_d{d}", um + D(d))
P
echo "r69_leave3 done $(date -u +%H:%M)" >> r65/done.log
