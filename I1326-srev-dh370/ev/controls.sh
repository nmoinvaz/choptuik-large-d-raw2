#!/bin/bash
# controls of s_review.py; each must exit 1 where marked
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=/home/nathan/Source/out-srev
PY=/home/nathan/Source/venv-1326k/bin/python
cd /home/nathan/Worktrees/choptuik-large-d/i1326-srev
S="nice -n 10 $PY solver/rt/s_review.py"
A="--gdir $O/nc150 --vec $O/nc150_vec.npz"
echo "git $(git rev-parse --short HEAD)"; date -u '+%F %H:%M'
echo "== cmp, f64, all 280 b, c 13,145,253 (expect exit 0; from f64_150, not rerun)"
$S cmp --out $O/f64_150 --theirs $O/sw150 --be f64 --tol 1e-6 | tail -5; echo "exit ${PIPESTATUS[0]}"
echo "== cmp, ball, all 280 b (expect exit 0)"
$S cmp --out $O/arb150 --theirs $O/sw150 --be arb --tol 1e-6 | tail -5; echo "exit ${PIPESTATUS[0]}"
for m in weight dropgroup; do
  echo "== run + cmp --mutate=$m, b 0,1,50,99,100,101,150,200 (expect exit 1)"
  $S run $A --be f64 --c 13,145,253 --b 0,1,50,99,100,101,150,200 --mutate=$m --out $O/ctl_${m}_r2 > /dev/null 2>&1
  $S cmp --out $O/ctl_${m}_r2 --theirs $O/sw150 --be f64 --tol 1e-6 --mutate=$m | tail -5; echo "exit ${PIPESTATUS[0]}"
done
echo "== ddcheck c 253 b 0 (expect exit 0)"
$S ddcheck $A --c 253 --b 0 | tail -2; echo "exit ${PIPESTATUS[0]}"
for m in dropsum ddperturb; do
  echo "== ddcheck --mutate=$m (expect exit 1)"
  $S ddcheck $A --c 253 --b 0 --mutate=$m | tail -2; echo "exit ${PIPESTATUS[0]}"
done
