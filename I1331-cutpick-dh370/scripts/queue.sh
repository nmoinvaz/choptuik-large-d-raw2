#!/bin/bash
# queue.sh JOBFILE NPROC [EXTRA...]: runs r4_trace.sh for each line "ROUND FAMILY NAME P" of JOBFILE, NPROC at a time
cd /home/nathan/Source/out-cutpick || exit 1
J=$1; N=$2; shift 2
export QEXTRA="$*"
xargs -a $J -L1 -P $N bash -c 'scripts/r4_trace.sh "$@" $QEXTRA' _
