#!/bin/bash
# solution 11 from its second state (J 170, map a 0.0172), window's top at 1.08 omega as in run11c.sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; cd ~/Source/out-modes11/solver/inner_conv || exit 2; O=~/Source/out-modes11
nice -n 10 ~/Source/venv-1328s4/bin/python -W ignore mode_field.py spectrum $O/s11_Dinf_M57_J170_a0.0172.txt --J=130 --M=47 --top=1.08 --out=$O/top108/state2 --procs=2 > $O/r_state2.log 2>&1; echo "exit $?" >> $O/r_state2.log; echo "end $(date -u +%H:%M)" > $O/endd
