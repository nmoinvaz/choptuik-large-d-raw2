#!/bin/bash
# solution 15: in double precision the rates below 2 are lost at (150, 55) (the known rates 0 and 1 are off by order 1), so list and count only right of L = 2.003, and count right of L = 2.3 (between the first and the second pair):
# the roots near the stored forecast at two blocks and from a second state, then the count by winding numbers with 48 and 96 pieces
export OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3; O=~/Source/out-modes15; cd $O/solver/inner_conv || exit 2; A=$O/n15_m57.txt; B=$O/n15_m57b.txt; T=$O/s15q; F=$O/chain_forecast_15.csv; mkdir -p $T/state2
run() { echo "== $(date -u +%H:%M) mode_field.py $*"; nice -n 10 ~/Source/venv-1326k/bin/python -W ignore mode_field.py "$@"; echo "exit $?"; }
C="--top=1.0716 --line=0.003 --procs=4"
run spectrum $A --J=140 --M=51 $C --out=$T --start=$F > $O/r15q_51.log 2>&1; run spectrum $A --J=150 --M=55 $C --out=$T --start=$F > $O/r15q_55.log 2>&1; run spectrum $B --J=150 --M=55 $C --out=$T/state2 --start=$F > $O/r15q_state2.log 2>&1; echo "end $(date -u +%H:%M)" > $O/end15q
for p in 48 96; do run walk $A --J=150 --M=55 --line=0.3 --out=$T --list=$T/spectrum_J150_M55.json --pieces=$p --procs=5 > $O/r15q_walk$p.log 2>&1; done; echo "end $(date -u +%H:%M)" > $O/end15x
