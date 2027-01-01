#!/bin/bash
# usage: run_plant.sh TAG [extra]     planted modes on solution 3, D 5, l = 2, x_min 0.0016
. /home/nathan/Source/out-sph3b/scripts/env.sh
R=$S/r3/ctl/plant; mkdir -p $R; cd $W; t=$1; shift
nice -n 10 $PY nonspherical_second.py sw plant $S/r3/bg/D5/f96_5_nq2400.npz 2 --xmin=0.0016 --dxi=0.02 --cfl=0.8 --iters=40 "$@" > $R/plantD5_$t.log 2>&1
echo "exit $?" >> $R/plantD5_$t.log
