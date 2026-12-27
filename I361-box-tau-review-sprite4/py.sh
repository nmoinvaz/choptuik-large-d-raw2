#!/bin/bash
# usage: py.sh SCRIPT ARGS...  (adds the sample options; runs from solver/inner_conv under nice and a memory cap)
OPT="--rho=1/36 --Jc=130 --Mc=121 --M2=161 --dN=80 --dL=130 --xsum=small --ell=3,5,8,12,16,20,25,30,35 --tol=1e-14 --errv=weighted"
cd ~/wtaurev/solver/inner_conv
ulimit -v ${MEMKB:-3000000}
exec nice -n 10 ~/venv/bin/python "$@" $OPT
