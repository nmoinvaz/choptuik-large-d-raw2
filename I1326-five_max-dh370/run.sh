#!/bin/bash
# run.sh TAG IN OUT ARGS...   one solve of flow_period on one thread; logs/TAG.log
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=1
P=/home/nathan/Worktrees/choptuik-large-d/five_max/solver/newmath/flow_period/target/release/flow_period
cd /home/nathan/Source/out-five_max
tag=$1; in=$2; out=$3; shift 3
ulimit -t 40000
nice -n 10 $P solve $in $out "$@" > logs/$tag.log 2>&1
echo "$tag rc=$? $(tail -n 1 logs/$tag.log | cut -c1-140)" >> logs/done.txt
