#!/bin/sh
# queue_plant3.sh: after jobs_E, sw plant at l 3 on the D 4 solution 2 background (must pass) and with --eps=0 (must fail)
cd /Users/nathan/Source/out-sph4/r1 || exit 2
/Users/nathan/.local/bin/wait-arriba log queue_E.log -p ' end$' --existing >/dev/null 2>&1 || exit 1
PY=/Users/nathan/Source/venv-1328s4/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
BG=$PWD/bg512/I1326-whole-d-dh170_at_s2_D4_M96_nq800.npz
SM=/Users/nathan/Worktrees/choptuik-large-d/sph4/solver/newmath
for e in "" "--eps=0"; do
  (cd $SM && nice -n 10 $PY nonspherical_second.py sw plant $BG 3 --xmin=0.0016 --dxi=0.02 --cfl=0.8 $e) > plant${e:+_eps0}.log 2>&1
  echo "plant $e exit $?" >> plant_exits.log
done
date -u '+%Y-%m-%d %H:%M:%S end'
