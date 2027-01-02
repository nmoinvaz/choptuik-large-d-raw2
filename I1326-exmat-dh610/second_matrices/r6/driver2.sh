#!/bin/bash
# detached: addition 2 (S twice, 14 and 8 nodes, float64, 3 procs) once Z1 has ended
export PATH=$HOME/.local/bin:$PATH FPROCS=3
cd /home/nathan/Source/out-exmat/r6
[ -f z1/z1.json ] || exit 1
( sleep 1; echo "$(date -u '+%H:%M') S float64 done (trigger for addition 2, Z1 ended)" >> pipeline.log ) &
bash ./addition2.sh > addition2.log 2>&1
echo "$(date -u '+%F %H:%M') addition2 exit $?" >> driver.log
