#!/bin/bash
# usage: run_solve.sh START.rts OUT.rts LOG   rtshoot newton from a start, all directions, one thread (the binary has no --cut or --noise)
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
M=$(awk '$1=="M"{print $2}' "$1")
ulimit -t 5400
nice -n 10 ~/Source/out-ringsup/bin/rtshoot2 newton "$1" "$2" --kc=$((2*M>120?2*M:120)) --ks=240 --iter=8 --tol=1e-8 > "$3" 2>&1
echo "exit $?" >> "$3"
