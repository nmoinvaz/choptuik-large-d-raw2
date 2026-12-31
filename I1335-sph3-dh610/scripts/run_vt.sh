#!/bin/bash
# usage: run_vt.sh RUN BG.npz TAG TYPE(vector|test) L [extra vector_waves args]
. /home/nathan/Source/out-sph3b/scripts/env.sh
R=$S/$1; mkdir -p $R/v; cd $W
BG=$2; TAG=$3; T=$4; L=$5; shift 5
nice -n 10 $PY vector_waves.py rates $BG $L --type=$T "$@" --csv=$R/v/${T:0:3}_${TAG}_l$L.csv > $R/v/${T:0:3}_${TAG}_l$L.log 2>&1
echo "exit $?" >> $R/v/${T:0:3}_${TAG}_l$L.log
