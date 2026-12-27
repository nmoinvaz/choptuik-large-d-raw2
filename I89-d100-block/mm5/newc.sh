#!/bin/bash
# the refined D = 100 center: its two enclosures, and the center again by the repository's program
cd ~/Source/out-89y0/repo/solver/inner_conv || exit 9; P=~/Source/venv-1326k/bin/python; O=../../..; export OMP_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=4
one() { t=$1; shift; echo "start $t $(date -u +%T)" >> $O/newc.rc; nice -n 6 $P -u "$@" > $O/newc_$t.log 2>&1; echo "$t rc $? $(date -u +%T)" >> $O/newc.rc; }
one again far_weighted_defect.py refine --fields=$O/f90.pkl --center=$O/c90_73_90_100.npz --out=$O/c90_73q_90_100.npz --steps=1 &
one f90r far_weighted_cert.py fields --center=$O/c90_73r_90_100.npz --N=200 --L=160 --X=1.02 --SG=0.2 --out=$O/f90r.pkl &
one x12r far_weighted_cert.py fields --center=$O/c90_73r_90_100.npz --N=200 --L=160 --X=1.2 --SG=0.02 --out=$O/f90rx12.pkl &
wait; echo "newc end" >> $O/newc.rc
