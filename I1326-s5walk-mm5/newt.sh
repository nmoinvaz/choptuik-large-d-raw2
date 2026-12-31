#!/bin/bash
# newt.sh STATE NAME [ITER] [HARM]: Newton in the harmonics up to HARM (64) with a fresh double-double exact Jacobian at every
# step (rtl10 newton --harm). Stops at the solver's floor, at its tolerance or after ITER steps. Output in newt/NAME.rts and
# newt/NAME.log.
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=12
O=/Users/nathan/Source/out-s5walk
mkdir -p $O/newt
{
    date -u '+begin %Y-%m-%d %H:%M:%S'
    nice -n 10 gtimeout 3600 $O/bin/rtl10 newton $O/$1.rts $O/newt/$2.rts --harm=${4:-64} --iter=${3:-8} --kc=256 --ks=320 2>&1
    echo "exit $?"
    date -u '+end %Y-%m-%d %H:%M:%S'
} > $O/newt/$2.log
echo "NEWT DONE $2"
