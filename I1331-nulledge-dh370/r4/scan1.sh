#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Source/out-nulledge/r4
S=/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/near_null_edge.py
for sp in FIXED:s1:a:1:0.1; do
  t=$(echo $sp | tr ':' '_')
  for N in 320 640; do
    nice -n 10 $PY $S scan $sp $N -0.4 0.4 33 ${t}_N${N}_scan.jsonl 4 > ${t}_N${N}_scan.log 2>&1
  done
done
echo done > scan1.done
