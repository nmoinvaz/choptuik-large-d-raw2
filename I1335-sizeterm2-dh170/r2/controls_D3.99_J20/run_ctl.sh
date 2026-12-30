#!/bin/bash
SM=/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath/size_match.py
PY=/home/nathan/Source/venv-1326s5/bin/python
ST=/home/nathan/Source/out-sizeterm2/in/states/d39b_D3.9900_M64.npz
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for mu in none notie nothird pole10 wrong_lambda wrong_null scale2; do
  a=""; [ $mu != none ] && a="--mutate=$mu"
  nice -n 10 $PY -u $SM verify $ST --J=20 --ku=36 --tol=1e-10 --guess=-0.01087+0.5635j --work=. --procs=3 $a > verify_$mu.log 2>&1
  echo "$mu exit $?" >> exits.log
done
echo ALLDONE >> exits.log
