#!/bin/bash
# D 5 once on the third grid, from the second grid's solution
. /Users/nathan/Source/out-flow6/lib.sh; cd $O
/usr/bin/time -l -o mem_s6_5_G3.txt bash -c '. /Users/nathan/Source/out-flow6/lib.sh; run "$@"' _ 4 solve sol/s6_5_G2.txt sol/s6_5_G3.txt it=8 $G3 tol=1e-13 > logs/s6_5_G3.log 2>&1
echo "$(date -u +%H:%M) $(tail -1 logs/s6_5_G3.log) peak $(awk '/maximum resident/{printf "%.2f GB", $1/1e9}' mem_s6_5_G3.txt)"
echo "constraint $(run 4 constraint sol/s6_5_G3.txt | tail -1)"
RAYON_NUM_THREADS=1 /Users/nathan/Source/venv-1326k/bin/python /Users/nathan/Worktrees/choptuik-large-d/flow6/solver/newmath/flow_period.py center sol/s6_5_G3.txt --bin=$P
echo "G3 DONE"
