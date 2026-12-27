#!/bin/bash
# usage: run_author.sh I
I=$1
cd ~/outtaurev/author_copy
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
ulimit -v 5500000
exec nice -n 10 ~/venv/bin/python nk_box_tau.py 0 1/10000 9 ~/outtaurev/author_run/dir 90 41 27 $I ~/outtaurev/author_run/out $OPT --freeze=300 "${@:2}"
