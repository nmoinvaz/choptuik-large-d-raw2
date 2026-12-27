#!/bin/bash
# the final |X'P F| and ||(1 - P)F|| at the refined center for the closing test, and the check with its controls again
cd ~/Source/out-89y0/repo2/solver/inner_conv || exit 9; P=~/Source/venv-1326k/bin/python; O=../../..; export OMP_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4
nice -n 5 $P -u far_weighted_defect.py bound --fields=$O/f90r.pkl --fields_x=$O/f90rx12.pkl --center=$O/c90_73r_90_100.npz --out=$O/xf_90_33_J90.json > $O/bnd2_r.log 2>&1; echo "bound rc $? $(date -u +%T)" >> $O/bnd2.rc
export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
for m in base cut power section value; do (nice -n 5 $P -u far_weighted_defect.py check_bound --fields=$O/f90.pkl --center=$O/c90_73_90_100.npz --mutate=$m --tmp=$O/chc_$m.npz > $O/chc_$m.log 2>&1; echo "$m rc $? FAIL lines $(grep -c '^FAIL' $O/chc_$m.log)" >> $O/bnd2.rc) & done; wait
echo "bnd2 end" >> $O/bnd2.rc
