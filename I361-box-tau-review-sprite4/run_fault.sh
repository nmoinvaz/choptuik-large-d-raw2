#!/bin/bash
# usage: run_fault.sh FAULT I   (output dir per fault)
F=$1; I=$2; mkdir -p ~/outtaurev/fault_$F/out; D=~/outtaurev/fault_$F/dir; mkdir -p $D; ln -sf ~/intau/poly.json $D/poly.json; if [ "$I" = 13 ]; then cp ~/outtaurev/X13.npy $D/X.npy; else cp ~/outtaurev/author_run/dir/X.npy $D/; fi; cp ~/intau/f210/s27_$I.npz $D/
cd ~/outtaurev/author_copy
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
ulimit -v 5500000
FAULT=$F nice -n 10 ~/venv/bin/python nk_box_tau_fault.py 0 1/10000 9 $D 90 41 27 $I ~/outtaurev/fault_$F/out $OPT --freeze=300
echo "exit code $?"
