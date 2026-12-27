#!/bin/bash
# the constants that depend on the refined center only: D2 beyond harmonic 169, and K, M_s, Lemma C, D1
cd ~/Source/out-89y0/repo/solver/inner_conv || exit 9; P=~/Source/venv-1326k/bin/python; O=../../..; export OMP_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4
one() { t=$1; shift; echo "start $t $(date -u +%T)" >> $O/newd.rc; nice -n 6 $P -u "$@" > $O/newd_$t.log 2>&1; echo "$t rc $? $(date -u +%T)" >> $O/newd.rc; }
one d2r far_weighted_cert.py d2 --center=$O/c90_73r_90_100.npz --fields=$O/f90r.pkl --nu1=169 --out=$O/d2r_90_169.json &
one allr far_weighted_cert.py all --center=$O/c90_73r_90_100.npz --fields=$O/f90r.pkl --Kdir=$O/K --out=$O/b90r.json --csv=$O/cert_c90_73r.csv &
wait; echo "newd end" >> $O/newd.rc
