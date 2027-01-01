#!/bin/bash
# selftest and its mutations on the module-only binary
cd ~/Worktrees/choptuik-large-d/flowms-only
export RAYON_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1
for m in $@; do
  nice -n 10 /home/nathan/Source/venv-1236/bin/python solver/newmath/flow_period.py selftest --bin=/home/nathan/Source/out-flowms/target5/release/flow_period ${m:+--mutate=$m} > ~/Source/out-flowms/r6/selftest_${m:-none}.log 2>&1
  echo "selftest mutate=${m:-none}: exit $?"
done
