#!/bin/bash
# usage: scanb.sh b
b=$1
NIT=40 SHIFT=$b nice -n 10 $PY -B bisect3.py ../r1p2/dsf_2_4.npz 1e-3 1.0 2.2 20 sb_$b.npz > sb_$b.log 2>&1
