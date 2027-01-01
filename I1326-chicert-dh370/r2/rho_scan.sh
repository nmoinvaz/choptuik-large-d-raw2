#!/bin/bash
# product 4 S^2 K2 eps against the ball radius, 280 groups, 10 steps per part, 5 processes
cd ~/Worktrees/choptuik-large-d/chicert/solver/rt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-exb/bin/python
R1=/home/nathan/Source/out-chicert/r1
O=/home/nathan/Source/out-chicert/r2
for rho in ${RHOS:-3e-7 3e-8 1e-8 3e-9}; do
  nice -n 10 $PY l_cert.py run --exist2 $R1 --ichi $R1/ichi_cert.npy --ics 1 --all --procs 5 --per 10 --rho $rho --out $O/rho_$rho.jsonl > $O/rho_$rho.log 2>&1
  echo "rho $rho | exit $? | $(tail -1 $O/rho_$rho.log)"
  $PY l_cert.py table $O/rho_$rho.jsonl --groups 280 > $O/rho_${rho}_table.csv
  grep -E '^(largest|4 S|K2)' $O/rho_${rho}_table.csv
done
