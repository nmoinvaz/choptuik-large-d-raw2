#!/bin/bash
# long.sh START NAME args...: the failed solve with more Newton steps
. /Users/nathan/Source/out-flow6/lib.sh; cd $O; s=$1; n=$2; shift 2
run 6 solve $s diag/$n.txt $G1 it=30 tol=1e-13 "$@" > diag/$n.log 2>&1
