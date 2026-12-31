#!/bin/bash
# levels 3-4 of the D 4 candidate on 9 processes, after level 2 (pid given) ends; level 4 encloses every window
cd /home/nathan/Worktrees/choptuik-large-d/exactcert/solver/proof || exit 1
PY=/home/nathan/Source/venv-1326n/bin/python
R2=/home/nathan/Source/out-exactcert/r2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
wait-arriba pid $1 > /dev/null 2>&1
[ -s $R2/state_D4_L2.pkl ] || { echo "no level 2 state"; exit 1; }
prev=$R2/state_D4_L2.pkl
i=3
for lv in "224 34 192 3" "288 44 256 2"; do
  set -- $lv
  out=$R2/state_D4_L$i.pkl
  extra=""
  [ $i = 4 ] && extra="--final=$R2/win_D4"
  echo "level $i n $1 K $2 prec $3 $(date -u '+%F %H:%M')"
  nice -n 10 $PY -u cone_cert_orbit.py run --state=$prev --jac=$R2/jac_D4_n80.npz --n=$1 --K=$2 --prec=$3 --iters=$4 --procs=9 --tol=3e-31 --out=$out $extra > $R2/L$i.log 2>&1 || { echo "level $i failed"; exit 1; }
  prev=$out
  i=$((i+1))
done
echo "chain done $(date -u '+%F %H:%M')"
