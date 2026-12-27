#!/bin/bash
# usage: run_mine2.sh STAGE I [extra]   STAGE = norms | ellnorms
S=$1; I=$2; shift 2
cd ~/wtaurev/solver/inner_conv
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
ulimit -v 5000000
OUT=~/outtaurev/${S}_$I.npz
exec nice -n 10 ~/venv/bin/python review_box_tau.py $S 0 1/10000 9 ~/outtaurev/author_run/dir 90 41 27 $I $OUT $OPT "$@"
