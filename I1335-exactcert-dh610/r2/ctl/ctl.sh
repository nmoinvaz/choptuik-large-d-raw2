#!/bin/bash
cd /home/nathan/Worktrees/choptuik-large-d/exactcert/solver/proof || exit 1
PY=/home/nathan/Source/venv-1326n/bin/python
R=/home/nathan/Source/out-exactcert/r2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for m in nojump nochord; do
  nice -n 10 $PY -u cone_cert_orbit.py run --state=$R/state_D4_L1_start.pkl --jac=$R/jac_D4_n80.npz --n=96 --K=14 --prec=192 --iters=2 --procs=2 --tol=3e-31 --mutate=$m --out=$R/ctl/state_$m.pkl > $R/ctl/$m.log 2>&1
  echo "$m exit $?" >> $R/ctl/exits.txt
done
