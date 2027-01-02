#!/bin/sh
# queue_plant5.sh: after the spacing runs, sw plant at l 2, x_min 0.0012 with --eps=0.03
cd /Users/nathan/Source/out-sph4/r1 || exit 2
/Users/nathan/.local/bin/wait-arriba log queue_F.log -p ' end$' --existing >/dev/null 2>&1 || exit 1
PY=/Users/nathan/Source/venv-1328s4/bin/python
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
BG=$PWD/bg512/I1326-whole-d-dh170_at_s2_D4_M96_nq800.npz
SM=/Users/nathan/Worktrees/choptuik-large-d/sph4/solver/newmath
(cd $SM && nice -n 10 $PY nonspherical_second.py sw plant $BG 2 --xmin=0.0012 --dxi=0.02 --cfl=0.8 --eps=0.03) > plant_l2_eps03.log 2>&1
echo "plant l 2 --eps=0.03 exit $?" >> plant_l2_exits.log
date -u '+%Y-%m-%d %H:%M:%S end'
