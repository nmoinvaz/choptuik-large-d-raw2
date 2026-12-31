#!/bin/bash
# usage: run_scalar.sh RUN BG.npz L TAG XMIN [B]
. /home/nathan/Source/out-sph3b/scripts/env.sh
R=$S/$1; B=${6:-14}; mkdir -p $R/s; cd $W
nice -n 10 $PY nonspherical_second.py sw rates $2 $3 --refine=0 --B=$B --xmin=$5 --dxi=0.02 --cfl=0.8 --checks=0 --csv=$R/s/sc_$4_l$3.csv > $R/s/sc_$4_l$3.log 2>&1
echo "exit $?" >> $R/s/sc_$4_l$3.log
