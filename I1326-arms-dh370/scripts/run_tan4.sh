#!/bin/bash
# usage: run_tan.sh STATE LOGPREFIX [F,I]
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 LADDER_ROWS=60 LADDER_TANGENT=1
[ -n "$3" ] && export LADDER_WORDS=$3
/usr/bin/time -v nice -n 10 /home/nathan/Source/out-arms/target/release/ladder "$1" /dev/null 0 1 1 > "$2_tangent.log" 2> "$2_time.log"
