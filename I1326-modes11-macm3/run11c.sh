#!/bin/bash
# solution 11 with the window's top at 1.08 omega, midway between the rates at 1.033 and 1.129: spectrum at two blocks, then the count by winding numbers
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; cd ~/Source/out-modes11/solver/inner_conv || exit 2; O=~/Source/out-modes11; A=$O/s11_Dinf_M57_J180_a0.0158017.txt; T=$O/top108
run() { echo "== $(date -u +%H:%M) mode_field.py $*"; nice -n 10 ~/Source/venv-1328s4/bin/python -W ignore mode_field.py "$@"; echo "exit $?"; }
run spectrum $A --J=120 --M=43 --top=1.08 --out=$T --procs=1 > $O/r_sp43.log 2>&1 &
run spectrum $A --J=130 --M=47 --top=1.08 --out=$T --procs=1 > $O/r_sp47.log 2>&1
wait; for p in 48 96; do run walk $A --J=130 --M=47 --top=1.08 --out=$T --list=$T/spectrum_J130_M47.json --pieces=$p --procs=2 > $O/r_walk$p.log 2>&1; done
echo "end $(date -u +%H:%M)" > $O/endc
