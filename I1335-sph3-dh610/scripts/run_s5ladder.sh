#!/bin/bash
# order ladders of stage 5, one process at a time
. /home/nathan/Source/out-sph3b/scripts/env.sh
for a in "4 0.01" "4 0.005" "8 0.02" "8 0.01" "8 0.005"; do set -- $a; ./run_s5.sh o$1d$2 test 2 --order=$1 --dxi=$2 --nochecks; done
echo done > $S/r5/ladder_done.txt
