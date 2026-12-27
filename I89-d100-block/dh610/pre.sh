#!/bin/bash
# the two inputs of the full run: the enclosure at X 1.2, and D2 beyond harmonic 169
cd $HOME/Source/out-farblock/inner_conv; P=$HOME/Source/venv-1326n/bin/python; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
one() { n=$1; shift; nice -n 5 /usr/bin/time -v $P far_weighted_cert.py "$@" > ../$n.log 2>&1; echo "$n rc $? $(date -u +%T)" >> ../pre.rc; }
one x12 fields --center=../c90_73_90_100.npz --N=200 --L=160 --X=1.2 --SG=0.02 --out=../f90x12.pkl &
one d2 d2 --center=../c90_73_90_100.npz --fields=../f90.pkl --nu1=169 --out=../d2_90_169.json &
wait; echo "pre end" >> ../pre.rc
