#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/exgaps/solver/rt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for mu in "" up cumsum exact32 const lowprec; do
  nice -n 10 /home/nathan/Source/venv-1326k/bin/python exgaps_round.py ${mu:+--mutate=$mu} > /home/nathan/Source/out-exgaps/round_${mu:-plain}.log 2>&1
  echo "round ${mu:-plain} exit $?" >> /home/nathan/Source/out-exgaps/round_exits.log
done
