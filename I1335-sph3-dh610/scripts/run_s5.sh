#!/bin/bash
# usage: run_s5.sh TAG TYPE L [extra vector_waves args]   solution 2, D 5.93125 background of bg5
. /home/nathan/Source/out-sph3b/scripts/env.sh
BG5=$S/in/sph2/I1335-sph2-dh170/r2/bg5/D5.931250000000003_nq400.npz
T=$1; Y=$2; L=$3; shift 3; O=$S/r5/v/${Y:0:3}_${T}_l$L
cd $W; nice -n 10 $PY vector_waves.py rates $BG5 $L --type=$Y "$@" --csv=$O.csv > $O.log 2>&1; echo "exit $?" >> $O.log
