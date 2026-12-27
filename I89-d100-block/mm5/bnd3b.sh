#!/bin/bash
# after the review: the controls of the bound, the check and the join, then the bound again with the right kappa
cd ~/Source/out-89y0/repo3/solver/inner_conv || exit 9; P=~/Source/venv-1326k/bin/python; O=../../..; export OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; : > $O/bnd3.rc
run() { n=$1; shift; nice -n 10 $P -u "$@" > $O/bnd3_$n.log 2>&1; echo "$n rc $? FAIL $(grep -c '^FAIL' $O/bnd3_$n.log) Traceback $(grep -c Traceback $O/bnd3_$n.log)" >> $O/bnd3.rc; }
for m in base kappa cut value; do run cb_$m far_weighted_defect.py check_bound --fields=$O/f90.pkl --center=$O/c90_73_90_100.npz --mutate=$m --tmp=$O/chd_$m.npz & done
for m in base ball norm; do run jn_$m far_weighted_block_join.py check $O/f90r.pkl --mutate=$m & done; wait
for m in base omega sign; do run ck_$m far_weighted_defect.py check --fields=$O/f90r.pkl --center=$O/c90_73r_90_100.npz --mutate=$m --tmp=$O/che_$m.npz & done; wait
export OMP_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=3
run bound far_weighted_defect.py bound --fields=$O/f90r.pkl --fields_x=$O/f90rx12.pkl --center=$O/c90_73r_90_100.npz --out=$O/xf3_90_33_J90.json
echo "bnd3 end" >> $O/bnd3.rc
