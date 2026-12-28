#!/bin/bash
# solution 11 at a larger block (140, 51): block (120, 43) misses the test field's own rate 0 at Im = omega by 0.057, above the table's 1e-3.  Window's top 1.08 omega as in run11c.sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; O=~/Source/out-modes11; cd $O/solver/inner_conv || exit 2; A=$O/s11_Dinf_M57_J180_a0.0158017.txt; B=$O/s11_Dinf_M57_J170_a0.0172.txt; T=$O/top108
run() { echo "== $(date -u +%H:%M) mode_field.py $*"; nice -n 10 ~/Source/venv-1328s4/bin/python -W ignore mode_field.py "$@"; echo "exit $?"; }
run spectrum $A --J=140 --M=51 --top=1.08 --out=$T --procs=3 > $O/r_sp51.log 2>&1
for p in 48 96; do run walk $A --J=140 --M=51 --top=1.08 --out=$T --list=$T/spectrum_J140_M51.json --pieces=$p --procs=3 > $O/r_walk51_$p.log 2>&1; done
run spectrum $B --J=140 --M=51 --top=1.08 --out=$T/state2 --procs=3 > $O/r_state2_51.log 2>&1; echo "end $(date -u +%H:%M)" > $O/ende
