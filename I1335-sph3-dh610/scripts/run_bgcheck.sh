#!/bin/bash
# usage: run_bgcheck.sh RUN NAME      sw bg on RUN/bg/NAME/*_nq2400.npz
. /home/nathan/Source/out-sph3b/scripts/env.sh
R=$S/$1; cd $W
nice -n 10 $PY nonspherical_second.py sw bg $R/bg/$2/*_nq2400.npz > $R/logs/bgcheck_$2.log 2>&1
echo "exit $?" >> $R/logs/bgcheck_$2.log
