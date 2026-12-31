#!/bin/bash
# usage: run_sample.sh RUN STATE.rts NAME NT     (RUN is a round folder: r3, r4, ...)
. /home/nathan/Source/out-sph3b/scripts/env.sh
R=$S/$1; mkdir -p $R/bg/$3 $R/logs; cd $W
nice -n 10 $PY nonspherical_second.py sample $2 --out=$R/bg/$3 --nt=$4 --Nq=2400 > $R/logs/sample_$3.log 2>&1
nice -n 10 $PY nonspherical_second.py sw bg $R/bg/$3/*_nq2400.npz > $R/logs/bgcheck_$3.log 2>&1
echo "exit $?" >> $R/logs/bgcheck_$3.log
