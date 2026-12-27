#!/bin/bash
# |X'P F| in balls at the refined and at the stored center, J0 90
cd ~/Source/out-89y0/repo/solver/inner_conv || exit 9; P=~/Source/venv-1326k/bin/python; O=../../..; export OMP_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4
one() { t=$1; shift; nice -n 5 $P -u far_weighted_defect.py bound "$@" > $O/bnd_$t.log 2>&1; echo "$t rc $? $(date -u +%T)" >> $O/bnd.rc; }
one r --fields=$O/f90r.pkl --center=$O/c90_73r_90_100.npz &
one s --fields=$O/f90.pkl --center=$O/c90_73_90_100.npz &
wait; echo "bnd end" >> $O/bnd.rc
