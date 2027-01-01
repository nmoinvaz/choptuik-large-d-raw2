#!/bin/bash
# where.sh START NAME args...: two Newton steps with the place of the largest residual and step of each piece
. /Users/nathan/Source/out-flow6/lib.sh; cd $O; s=$1; n=$2; shift 2
FLOW_WHERE=1 run 6 solve $s diag/$n.txt $G1 it=2 tol=1e-13 "$@" > diag/$n.log 2>&1
